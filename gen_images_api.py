#!/usr/bin/env python3
"""
Monkey Finance — API image generator with BUILT-IN validation + auto re-roll.

Purpose: get every image right FIRST TIME so nothing needs fixing after.
Enforces, per image, in the REQUEST (so the model can't drift):
  - generationConfig.imageConfig.aspectRatio  ("16:9" main/thumbnail, "9:16" Short)
  - pure-white background line in the prompt
  - £-only line + character-reference anchors passed as input parts
And VALIDATES every returned image before saving, re-rolling in place on failure:
  - dimensions match the target orientation (not square / not wrong aspect)
  - background corners are near-pure-white (no grey/blue wash)
On save it also runs a whiten pass (flatten >=238 to pure 255) as a final safety net.
Batches of 10 then sleeps 60s (rate limits).

Usage:
  python3 gen_images_api.py <prompts_file> <out_dir> --slug salary --aspect 16:9 \
      [--model gemini-2.5-flash-image] [--anchors Monkey.png,Sarah.webp] \
      [--thumbnail]  (prompt file -> thumbnail.jpg, forces Pro + 16:9;
                      always the v4 PACKED-WHITE Wealth Logic layout.
                      v3 dark was RETIRED 24 Dec 2026 — there is no longer
                      any way to produce it; --dark now aborts.)

Prompts file = the 04-image-prompts.txt / short-image-prompts.txt format:
an optional header, a '===' divider, then one blank-line-separated prompt per scene,
each starting with its scene number.
"""
import json, requests, os, sys, time, re, argparse, base64, io, shutil
from PIL import Image
import numpy as np


def _dq(s):
    """Escape a filename for a Drive `q=` string, which is single-quoted.
    An episode title with an apostrophe ("Who's Richer") otherwise makes the query
    malformed and Drive answers 400. Backslashes must be escaped before quotes."""
    return s.replace("\\", "\\\\").replace("'", "\\'")
TOKEN='/home/user/ClaudeCode/token.json'
CHAR_REF_FOLDER='1ObdWnyzOsU6pOCvbd-I_bdDjShcC-yps'  # Character References
# Written descriptions of the five fixed characters, read off their reference artwork on 24 Dec 2026.
# The reference IMAGE alone is only an influence: labelling the anchors stopped James being drawn as
# Tom, but Tom still lost his teal overshirt in the next roll. Monkey is the one character that holds
# reliably, and the reason is that MONKEY_LINE also DESCRIBES him in words. These give the humans the
# same belt-and-braces, so the text and the picture say the same thing.
CHAR_LOOKS={
 'Tom':   'a white man with short brown hair and a short brown beard, in an open teal-blue shirt over a '
          'blue t-shirt, dark blue jeans and brown shoes.',
 'Emma':  'a white woman with long wavy blonde hair, in a navy blazer over a mustard-orange top, a long '
          'dark green skirt and brown ankle boots.',
 'Sarah': 'a woman with long wavy dark brown hair, in a coral cardigan over a mustard top, teal trousers '
          'and brown ankle boots.',
 'Aisha': 'a Black woman with shoulder-length dark curly hair, in a navy blazer over a pale blue striped '
          'shirt, olive-green trousers and brown shoes.',
 'James': 'a white man with short dark hair and a short brown beard, in a grey hooded sweatshirt, blue '
          'jeans and white trainers.',
}
FLASH='gemini-2.5-flash-image'
PRO='gemini-3-pro-image'
WHITE_LINE=("Pure flat #FFFFFF white background that fills the entire frame edge to edge, "
            "with absolutely no tint, gradient, vignette, grey wash or drop shadow. "
            "CRITICAL: do NOT draw an actual whiteboard object or any kind of frame around the scene — "
            "no rectangular whiteboard panel, no grey or coloured border, no outline box, no tray, "
            "no marker rail and no rounded corners. The illustration bleeds straight to all four edges on plain white.")
# Pence clause added 24 Dec 2026: "only in UK pounds using the £ symbol" made the model render a unit price
# of 32.69p as "£32.69p", which is nonsense. Any episode quoting a per-unit price hits this.
NO_INVENT_LINE=("TEXT ACCURACY — HARD RULE: draw ONLY the words and numbers this scene explicitly asks for. Do NOT add any other caption, heading, label, figure, percentage or price of your own, and never carry a number over from another scene. If the scene names no text, the image has NO text in it at all. An invented number is worse than no number.")
MONEY_LINE=("CRITICAL: show money only in UK currency. Pounds take the £ symbol (£7,600). "
            "A figure written with a trailing 'p' is PENCE and must NEVER also take a £ — write 32.69p, "
            "15p, 12-13p exactly as given, never £32.69p. Copy every money figure EXACTLY as the scene "
            "states it, adding no symbol it does not already have. "
            "ABSOLUTELY NO $ (dollar) or € (euro) symbols anywhere. No real company or person names on canvas.")
TEXT_LINE=("TEXT STYLE: any text, words, numbers, labels or arrows written on the canvas must be a SINGLE solid colour — "
           "bold BLACK by default, or bold RED only for a key stat/warning. NEVER use multicoloured, rainbow, or "
           "per-letter-different-colour lettering (it looks gimmicky and childish). Keep all lettering clean, consistent and legible.")
# Flash holds a reference image loosely, so reinforce the mascot outfit in TEXT too (where Flash listens
# reliably) — otherwise the green suit drifts to other colours, esp. in multi-anchor / unusual-pose scenes.
# MASCOT LOCK. Rewritten 24 Dec 2026: Sham spotted that Monkey looked like a different character
# in every thumbnail. The anchor image WAS being sent — the fault was that this line pinned only the
# SUIT COLOUR, while the thumbnail template told the model "bold 2D cartoon poster style ... clean
# bold black line art", which is an instruction to RESTYLE him. Text beats a loosely-held reference,
# so the face, fur, ears and rendering drifted on every roll. Fix: describe the canonical face, and
# state explicitly that only pose and expression may change.
MONKEY_LINE=("MASCOT CONSISTENCY — THE CHARACTER IS FIXED. Monkey is ONE specific recurring character and must be "
             "drawn as the SAME character every single time, matching the reference image exactly. "
             # Corrected 24 Dec 2026 against a 3x bust crop of the reference. The previous wording said
             # "small rounded ears set low", which is the OPPOSITE of the artwork, and never mentioned the
             # quiff or the shape of the face mask. Those gaps are why the face came out different each roll.
             "FACE AND BUILD (never vary these, and they are the whole identity): "
             "LARGE round ears that stick out WIDE from the sides of the head, pale pinkish-tan inside with a brown "
             "rim — they are prominent, NOT small and NOT flat to the head. "
             "A single pale tan face mask shaped like a wide heart or peanut covering the brow ridge AND the muzzle "
             "together in one continuous pale area, framed all around by soft mid-brown fur. "
             "A pointed brown quiff of fur sweeping up to a soft peak on top of the head. "
             # Eyes changed 24 Dec 2026 on Sham's instruction, from small dark ovals to large white eyes with
             # dark pupils. The old small dark eyes gave the face almost no range, which is part of why
             # every roll looked like a slightly different monkey.
             "LARGE round WHITE eyes — big white eyeballs each with a dark round pupil and a small white "
             "catchlight, set fairly close together inside the pale brow area, with thin dark eyebrows above "
             "them. The whites of the eyes are clearly visible and are what make him expressive — they are "
             "NEVER small dark dots or solid black ovals. "
             "A small flat nose with two tiny nostril dots, and a wide, warm smile. "
             "The head is SMALL relative to broad shoulders — roughly one fifth of his standing height. NEVER a "
             "big-headed chibi or caricature, and never a large muzzle or a dog-like snout. A slim brown tail. "
             "COSTUME (never vary this): a mid GREEN two-piece business suit with lighter green piping along the "
             "lapels, a pale mint-green shirt, a mid-green tie, and a single gold outlined 'M' badge on the left "
             "breast of the jacket; brown furry hands; brown shoes. NEVER change the suit to grey, blue, brown or "
             "any other colour, and never add a hat, glasses or other accessories. "
             "RENDERING: keep the soft hand-drawn illustrated look of the reference — gentle shading and a warm "
             "sketched line, NOT a hard flat vector or thick uniform black outline, and never a different art style "
             "from the reference. "
             # Added 24 Dec 2026 after a Flash sample: "businesslike" rendered as a scowl and "strained" as
             # bared teeth. The anchor was fine — effort/tension words in the scene prompt were overriding the
             # mascot's face. The expression range is now capped here, in ONE place, for every image.
             "EXPRESSION RANGE — HARD LIMIT: whatever the scene prompt says, Monkey keeps a warm, friendly face — a gentle closed-mouth smile, a soft neutral mouth, or an open happy smile. He is NEVER angry, never scowling, never snarling, never grimacing, never baring or gritting his teeth. Effort, worry, surprise or concern are shown with the EYEBROWS and the HANDS only, never by changing the mouth into a grimace. "
             "The gold 'M' badge on the left breast is REQUIRED in every image and must never be omitted. "
             "ONLY his pose and facial expression may change between images. His design, face, fur colour, costume "
             "and drawing style may NOT.")
# v3 (FULL-BLEED DARK) WAS RETIRED 24 Dec 2026 — DARK_LINE/DARK_TEXT_LINE deliberately deleted.
# Why: Sham put our thumbnails beside Wealth Logic's and the dark ones were the odd ones out.
# Both v3 thumbnails still live (Rent vs Buy xMNH7IbnieQ, Cash ISA lB5opl7lE_w) shared the same
# two faults — a Monkey head filling ~45% of the frame, and two pieces of unlabelled clip-art in
# the space Wealth Logic packs with labelled, recognisable objects. The white v4 salary thumbnail
# (ELNNdlxXkyY) hit the target with the identical pipeline, so the variable was the template, not
# the renderer. Keeping --dark selectable meant it kept getting chosen, so the option is gone.
# LIGHT thumbnail mode (--thumbnail --light), added 15 Dec 2026 after viewing the actual
# thumbnails of the two biggest performers on our topic: Wealth Logic's 640k salary-ranking
# winner is WHITE-background, while Damien's 477k UK version of the SAME topic is dark with
# no text. Background colour is not the causal variable; what the white winner does is PACK
# the frame (huge type, character floor-to-ceiling, labelled illustration band) so almost no
# bare white shows. WHITE_LINE/TEXT_LINE above are written for white SCENE art and are far too
# mild for a thumbnail, so use these instead when generating a white-background thumbnail.
# SETTLED 24 Dec 2026 — do not "improve" this again without Sham saying so.
# Midway through that session I decided white + a reserved type band was why our thumbnails did not
# resemble Wealth Logic's, and loosened both (scene backgrounds; character allowed beside the type).
# That was WRONG. Shown the two side by side Sham picked the white, soft-rendered, reserved-band
# version: "this one what the best, whatever you did here was correct". Both loosenings are reverted.
# The lesson: he wants OUR Monkey in THEIR composition, not their flat-vector art style. Copying
# their rendering produces a different-looking mascot every time, which is the thing he objects to
# most. Keep the white ground, the reserved type band, and MONKEY_LINE's soft-shaded lock.
LIGHT_LINE=("Pure flat #FFFFFF white background, and the frame is PACKED edge to edge — huge type across the top, "
            "the character waist-up on one side, and the subject filling the rest, so almost no empty white shows. "
            "Leave NO large bare areas of background anywhere. "
            "No whiteboard object, no frame, no border, no outline box and no rounded corners: "
            "the artwork bleeds straight to all four edges. "
            # The two rules below were added 24 Dec 2026 after Sham compared our thumbnails with
            # Wealth Logic's. They are the only two differences that mattered on inspection.
            "MONKEY SIZE — HARD RULE: Monkey occupies AT MOST the left or right ONE THIRD of the frame width, "
            "drawn from roughly the waist up so the suit and the gold 'M' badge are visible. NEVER a giant head "
            "or face filling half the frame — the head alone must stay under a quarter of the frame height. "
            "SUBJECT DENSITY — HARD RULE: the remaining TWO THIRDS is filled with large, specific, RECOGNISABLE "
            "objects drawn from the episode's own subject, and those objects CARRY REAL WORDS OR NUMBERS on them — "
            "price tags, signs, labelled plates, figures on banknote stacks, named stages on a chart. "
            "A viewer must be able to read three or four concrete facts from the picture before reading the title. "
            "NEVER generic unlabelled clip-art (a plain toy house, a bare coin pile, an empty jar) and never a "
            "mostly-empty area beside the character. "
            # Added 24 Dec 2026 (Sham): houses were running up behind the title on the rent-vs-buy roll.
            "TEXT CLEARANCE — HARD RULE: every piece of lettering sits in its own clear space. NOTHING may overlap, "
            "cross, touch or pass behind any text — not Monkey, not his head or hands, not a building, not an arrow, "
            "not a flag, not a background silhouette. The type band across the top is reserved for type alone: all "
            "illustration sits strictly BELOW it, and Monkey's head stops below the lettering. Every letter must be "
            "fully readable with clean empty background directly behind it.")
LIGHT_TEXT_LINE=("TEXT STYLE: all on-canvas text is MASSIVE bold condensed sans-serif BLOCK CAPITALS (Impact/Anton-style "
                 "poster type) filling roughly the top 45% of the frame edge to edge. The setup line is SOLID BLACK; "
                 "the punch line is WHITE inside a SOLID BRIGHT RED highlight rectangle. "
                 "NEVER multicoloured, rainbow or per-letter-different-colour lettering, no outline, no glow, "
                 "never hand-drawn or sketchy. Clean, typographic and legible at small sizes.")

t=json.load(open(TOKEN))
KEY=t.get('gemini_tts_api_key') or t.get('gemini_api_key')
def drive_token():
    return requests.post('https://oauth2.googleapis.com/token',data={'client_id':t['client_id'],
        'client_secret':t['client_secret'],'refresh_token':t['refresh_token'],
        'grant_type':'refresh_token'}).json()['access_token']

def load_anchor_b64(name, at):
    """Fetch a character-reference image from Drive, return (mime,b64)."""
    r=requests.get('https://www.googleapis.com/drive/v3/files',
        params={'q':f"'{CHAR_REF_FOLDER}' in parents and name='{_dq(name)}' and trashed=false",
                'fields':'files(id,name,mimeType)'},headers={'Authorization':f'Bearer {at}'}).json()
    f=r['files'][0]
    data=requests.get(f"https://www.googleapis.com/drive/v3/files/{f['id']}",params={'alt':'media'},
        headers={'Authorization':f'Bearer {at}'}).content
    return f['mimeType'], base64.b64encode(data).decode()

def whiten(im, thresh=234):
    # Flatten near-white background to pure #FFFFFF with a soft ramp so anti-aliased
    # edges don't halo. thresh=234 cleans the typical 230-242 model wash while keeping
    # bold illustration colour (whose min channel sits well below 220). Applied on SAVE.
    a=np.asarray(im.convert('RGB')).astype('float32'); mn=a.min(axis=2)
    out=a.copy(); out[mn>=thresh]=255.0
    lo=thresh-16; band=(mn>=lo)&(mn<thresh)
    f=((mn[band]-lo)/(thresh-lo))[:,None]; out[band]=a[band]*(1-f)+255.0*f
    return Image.fromarray(np.clip(out,0,255).astype('uint8'))

def validate(im, aspect, light=False):
    """Return (ok, reason). Re-roll only on hard failures: wrong orientation/aspect,
    or a background that is wrong for the mode.

    light=False (scene art, white background): re-roll on a PERVASIVE grey wash (even the
    whitest corner is tinted). Mild tint is left to the save-whiten pass, so good images
    (e.g. content near a corner) still pass.

    light=True (v4 THUMBNAIL, packed white): permissive, because a packed thumbnail
    legitimately has artwork in its corners. Only the real failure mode is caught — the
    model drifting back to a dark background. The old dark=True branch went with v3 on
    24 Dec 2026."""
    w,h=im.size
    ratio=max(w,h)/min(w,h)
    if abs(w-h) < 0.08*max(w,h):  return False, f'square {w}x{h}'
    if aspect=='16:9' and w<=h:   return False, f'not landscape {w}x{h}'
    if aspect=='9:16' and h<=w:   return False, f'not portrait {w}x{h}'
    if ratio < 1.4:               return False, f'aspect too square {w}x{h} ({ratio:.2f})'
    a=np.asarray(im.convert('RGB'))
    corners=[a[:40,:40],a[:40,-40:],a[-40:,:40],a[-40:,-40:]]
    mins=[int(c.reshape(-1,3).mean(0).min()) for c in corners]
    if light:
        # Deliberately permissive: a PACKED white thumbnail legitimately has artwork
        # running into its corners, so the scene-art grey-wash rule below would re-roll
        # good images. Only catch the real failure mode — the model drifting to a dark
        # background when the packed-white v4 layout was asked for.
        if max(mins) < 150:
            return False, f'background not light (v4 requires packed white) corners min={mins}'
        return True, 'ok'
    if max(mins) < 232:           # whitest corner still tinted -> pervasive wash
        return False, f'pervasive grey wash corners min={mins}'
    return True, 'ok'

THROTTLE_WAITS=[60,120,240,300,300,300]  # spend-cap throttle needs minutes, not seconds
def gen_one(prompt, aspect, model, anchor_parts, retries=6, light=False):
    bg_line  = LIGHT_LINE      if light else WHITE_LINE
    txt_line = LIGHT_TEXT_LINE if light else TEXT_LINE
    body_parts=[{"text": prompt+"\n\n"+bg_line+"\n"+NO_INVENT_LINE+"\n"+MONEY_LINE+"\n"+txt_line+"\n"+MONKEY_LINE}]+anchor_parts
    payload={"contents":[{"parts":body_parts}],
             "generationConfig":{"responseModalities":["IMAGE"],
                                 "imageConfig":{"aspectRatio":aspect}}}
    url=f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={KEY}'
    for attempt in range(retries+1):
        r=requests.post(url,json=payload,timeout=180)
        if r.status_code!=200:
            # A 429 here is usually the spend-cap THROTTLE ("temporarily rate-limited ... wait before
            # retrying"), not the hard cap, and it lasts minutes rather than seconds. Two 30s retries
            # were nowhere near enough: a 128-image run died twice partway through. Back off properly
            # and the batch rides it out unattended. The hard cap ("has exceeded") cannot be waited
            # out, so that one still fails fast and says so.
            if r.status_code==402:
                raise RuntimeError('Gemini prepayment credits are DEPLETED - add funds at '
                                   'https://aistudio.google.com/projects. Retrying will not help.')
            if r.status_code==429 and 'has exceeded' in r.text:
                raise RuntimeError('Gemini project has EXCEEDED its monthly spend cap - raise it at '
                                   'https://aistudio.google.com/spend. Waiting will not clear this.')
            if r.status_code in (429,503) and attempt<retries:
                wait=THROTTLE_WAITS[min(attempt,len(THROTTLE_WAITS)-1)] if r.status_code==429 else 30
                print(f'    {r.status_code} - waiting {wait}s then retrying', flush=True)
                time.sleep(wait); continue
            raise RuntimeError(f'API {r.status_code}: {r.text[:200]}')
        parts=r.json()['candidates'][0]['content']['parts']
        b64=next((p['inlineData']['data'] for p in parts if 'inlineData' in p), None)
        if not b64:
            if attempt<retries: continue
            raise RuntimeError('no image in response')
        im=Image.open(io.BytesIO(base64.b64decode(b64))).convert('RGB')
        ok,reason=validate(im, aspect, light=light)
        if ok:
            # whiten() flattens near-white to pure #FFFFFF — correct for both white scene
            # art and the packed-white v4 thumbnail, which is now the only thumbnail mode.
            return whiten(im), attempt
        print(f'      re-roll ({reason})')
    # final attempt failed validation -> return last, flag
    return whiten(im), -1

def parse_prompts(path):
    txt=open(path,encoding='utf-8').read()
    if '===' in txt: txt=txt.split('===',1)[1]
    blocks=[b.strip() for b in txt.split('\n\n') if b.strip() and re.match(r'^\d+\s',b.strip())]
    return blocks

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('prompts'); ap.add_argument('out_dir')
    ap.add_argument('--slug',required=True)
    ap.add_argument('--aspect',default='16:9',choices=['16:9','9:16'])
    ap.add_argument('--model',default=FLASH)
    ap.add_argument('--redo',default='',help='scene numbers to regenerate even if the file exists')
    ap.add_argument('--anchors',default='Monkey.png')  # white-eyed anchor, redrawn 24 Dec 2026
    ap.add_argument('--suffix',default='')   # e.g. _short
    ap.add_argument('--thumbnail',action='store_true')
    # Thumbnail background. v4 (Sham, 15 Dec 2026) is the PACKED-WHITE Wealth Logic
    # layout, and since 24 Dec 2026 it is the ONLY one — v3 dark is retired. --dark is
    # still accepted purely so an old command ABORTS LOUDLY instead of silently
    # producing a v4 thumbnail its author did not expect. --light is a no-op (default).
    ap.add_argument('--dark',action='store_true')
    ap.add_argument('--light',action='store_true')
    ap.add_argument('--only',default='')      # comma scene numbers to (re)gen only
    # Flash image (Nano Banana) Tier-1 limit is 500 RPM / 500K TPM / 2000 RPD — huge.
    # Sequential gen uses <1% of that, so default to a tiny courtesy pause, not 60s.
    ap.add_argument('--sleep',type=float,default=1.0)  # seconds between batches
    ap.add_argument('--batch',type=int,default=25)     # pause every N images
    a=ap.parse_args()
    if a.dark:
        ap.error('--dark was retired on 24 Dec 2026: the v3 full-bleed dark thumbnail no '
                 'longer exists. Packed-white v4 (the Wealth Logic layout) is the only '
                 'thumbnail standard. Re-run without --dark.')
    # Start clean: wipe the output dir so stale images from a PREVIOUS episode
    # cannot be swept up by a downstream glob/upload (this reused scratchpad dir
    # once mixed last episode's _mortgage frames into a new run). Skip the wipe
    # when regenerating specific scenes (--only), which writes into an existing set.
    if not a.only and os.path.isdir(a.out_dir):
        shutil.rmtree(a.out_dir)
    os.makedirs(a.out_dir,exist_ok=True)
    at=drive_token()
    # Anchors are LABELLED (24 Dec 2026). They used to be bare image parts, which is fine for a single
    # anchor but breaks the moment there are several: with Monkey + Tom + Emma + James attached and no
    # labels, the model has no way to tell which image is which name, so it invented all three humans
    # and drew James as a different man entirely. Each anchor now gets a text part naming it first.
    anchors=[]
    for nm in [x for x in a.anchors.split(',') if x.strip()]:
        nm=nm.strip()
        mime,b64=load_anchor_b64(nm,at)
        who=os.path.splitext(nm)[0].split('-')[0]
        look=CHAR_LOOKS.get(who,'')
        anchors.append({"text":
            f"The next image is the character reference for {who}. Whenever {who} appears in the scene, "
            f"draw {who} to match this reference exactly — same face, hair, build, clothing and colours. "
            + (f"{who} is {look} " if look else "")
            + f"Do not invent a different-looking {who}, and never give {who} another character's clothes."})
        anchors.append({"inline_data":{"mime_type":mime,"data":b64}})
    # --thumbnail always runs on Pro at 16:9 regardless of --model/--aspect, so report
    # what will ACTUALLY be used (the banner used to print the unused Flash default).
    print(f'{len(anchors)} anchor(s); model={PRO if a.thumbnail else a.model}; '
          f'aspect={"16:9" if a.thumbnail else a.aspect}'
          f'{"; packed-white validation (v4 Wealth Logic layout — the only thumbnail standard)" if a.thumbnail else ""}')
    if a.thumbnail:
        # Accept EITHER a single prompt or a numbered multi-prompt file, so a set of
        # Test & Compare variants can be generated in one run. The whole file used to be
        # read as one prompt, which silently fused several variants into one image.
        try:
            prompts=parse_prompts(a.prompts)
        except Exception:
            prompts=[]
        if len(prompts)<2:
            prompts=[open(a.prompts,encoding='utf-8').read().strip()]
        for i,prompt in enumerate(prompts,1):
            im,att=gen_one(prompt,'16:9',PRO,anchors,light=True)
            name='thumbnail.jpg' if i==1 else f'thumbnail-{i}.jpg'
            p=os.path.join(a.out_dir,name); im.save(p,quality=92)
            print(f'{name} -> {p} ({im.size}) {"OK" if att>=0 else "VALIDATION FAILED - review"}')
        return
    prompts=parse_prompts(a.prompts)
    only=set(int(x) for x in a.only.split(',') if x.strip()) if a.only else None
    redo=set(int(x) for x in a.redo.split(',') if x.strip()) if a.redo else set()
    print(f'{len(prompts)} prompts')
    failed=[]
    for i,block in enumerate(prompts,1):
        n=int(re.match(r'^(\d+)',block).group(1))
        if only and n not in only: continue
        fn=f'{n:03d}{a.suffix or ("_"+a.slug)}.jpg'
        p=os.path.join(a.out_dir,fn)
        # Resume safety (24 Dec 2026). A 128-image run stopped halfway when the Gemini project hit its
        # monthly spend cap. Re-running it would have regenerated — and re-charged for — every image
        # already on disk. An existing file is now left alone unless --redo names its scene.
        if os.path.exists(p) and n not in redo:
            print(f'  {fn} already present - skipped'); continue
        im,att=gen_one(block,a.aspect,a.model,anchors)
        im.save(p,quality=92)
        flag='' if att>=0 else '  <-- VALIDATION FAILED, review'
        print(f'  {fn} {im.size}{flag}')
        if att<0: failed.append(n)
        if a.sleep>0 and i%a.batch==0 and i<len(prompts):
            print(f'  ...{a.batch} done, pausing {a.sleep}s'); time.sleep(a.sleep)
    print('DONE.', f'{len(failed)} need manual review: {failed}' if failed else 'all validated OK.')

if __name__=='__main__':
    main()
