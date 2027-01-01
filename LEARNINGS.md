# Monkey Finance — Technical Learnings Archive

Every pattern, bug, fix and convention discovered across sessions. Split out
of `CLAUDE.md` on 16 Dec 2026 — it was 75 KB of the 137 KB that loaded on
every session.

**The binding operating rules are summarised in `CLAUDE.md` under
"Non-Negotiable Operating Rules".** This file holds the *detail* behind them:
the exact fix sequences, the measurements, the reasoning and the history.

**Read this file when:** a tool or environment step fails, you need an exact
setup sequence, or you want the evidence behind a rule. **Append new
learnings here, not to `CLAUDE.md`** — add a one-line rule to CLAUDE.md only
if it changes what every future session must do.

> Bullets are reproduced verbatim from the original log, grouped by area.
> Where two bullets on the same subject disagree, the later date wins; several
> carry an explicit SUPERSEDES or CORRECTION note.

## Environment & auth (aeneas, tokens, OAuth, APIs)

- **UTF-8 decoding**: All Drive text/CSV downloads must use `r.content.decode('utf-8')` — `r.text` silently corrupts em-dashes and £ signs (latin-1 default).
- **Whisper alignment**: Use end-word boundary method (last 6 words of scene → `word["end"]`). Add `validate_and_fix_timings()` pass after alignment to catch speech-rate outliers (flag if duration < 0.4× or > 2.5× expected at the video's measured wpm).
- **YouTube API**: Must be enabled in Google Cloud Console before first upload (project 452685133802). YouTube uses a separate refresh token (`youtube_refresh_token`) from Drive.
- **Drive folder ID verification**: At the start of any new session that involves saving pipeline files, always confirm the episode folder ID via a Drive search before saving anything. Never trust a cached ID in CLAUDE.md without verification. After creating or finding the correct folder, update CLAUDE.md immediately.
- **YouTube Brand Account**: Monkey See Money is a Brand Account on the same Google email as Digital Fusion. Always run `setup_youtube_auth.py` and select **Monkey See Money** — not the personal/Digital Fusion account. The wrong channel auth will silently upload to the wrong channel.
- **YouTube auth scope**: `setup_youtube_auth.py` now requests both `youtube` and `youtube.force-ssl` scopes — the force-ssl scope is required for posting comments. If comment posting returns 403, re-run auth.
- **aeneas forced alignment**: replaces Whisper-based matching in `generate_timings_whisper.py`. Install: `apt-get install -y libespeak-dev` then `pip install setuptools==65.5.0 && python setup.py install` from extracted aeneas-1.7.3.0 source, then `pip install --upgrade setuptools`. Requires patching `wavfile.py` to replace `numpy.fromstring` with `numpy.frombuffer`. Takes 16kHz mono WAV — script converts MP3 automatically via ffmpeg. Duration range 1.48s–14.24s, zero suspects, no post-processing needed.
- **YouTube transcript extraction**: yt-dlp and youtube-transcript-api both get 403 from this server's IP — YouTube blocks it. Use Gemini API instead: `POST https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={gemini_key}` with `{"file_data": {"mime_type": "video/*", "file_uri": "https://www.youtube.com/watch?v=VIDEO_ID"}}` as a part alongside the text prompt. Gemini natively reads YouTube URLs and returns full transcripts. Use model `gemini-3.8-flash` (as of Oct 2026 `gemini-2.5-flash` is RETIRED and 404s with 'no longer available to new users'; `gemini-2.0-flash` may hit quota). Also used to summarise competitor videos for growth-comment drafting.
- **yt-dlp SSL blocked**: yt-dlp fails on this server with SSL certificate errors (self-signed cert in chain). Use the YouTube Data API (`/youtube/v3/search` + `/youtube/v3/videos?part=snippet,statistics`) for competitor tag extraction instead. Same data, no SSL issues. Never attempt yt-dlp for YouTube — go straight to the Data API.
- **ALWAYS use aeneas for timings — NON-NEGOTIABLE**: Forced alignment via aeneas is mandatory for every episode. Proportional and Whisper fallbacks are BANNED for final output — they drifted up to 6 seconds vs aeneas on real measurement (e.g. Diane's chapter −6s, takeaways +6s). If aeneas fails, FIX the environment (libcaca0 pin + libespeak-dev + wavfile.py frombuffer patch) — do NOT downgrade to a fallback. A non-aeneas CSV is unacceptable output. If aeneas genuinely cannot run after real effort, stop and report it — never silently ship proportional/Whisper timings.
- **aeneas environment setup — full fix sequence**: On a fresh host, set up aeneas with these exact steps (all required, in order): (1) `apt-get install -y libcaca0=0.99.beta20-4build2` — the security update `0.99.beta20-4ubuntu0.1` 404s, so pin to the stable noble/main version; this also unblocks ffmpeg/ffprobe. (2) `apt-get install -y libespeak-dev`. (3) `pip install numpy` FIRST (aeneas's setup.py errors with "must install numpy before installing aeneas" if it's missing — common after a container reset). (4) `pip install "setuptools==65.5.0" wheel` (aeneas's old setup.py fails on newer setuptools with `install_layout`). (5) `pip install aeneas`. (6) `pip install --upgrade setuptools` to restore. (7) Patch `numpy.fromstring` → `numpy.frombuffer` on line ~78 of `/usr/local/lib/python3.11/dist-packages/aeneas/wavfile.py` (numpy 2.x removed `fromstring`; without this aeneas throws `AudioFileUnsupportedFormatError`). Verify with `python3 -c "from aeneas.executetask import ExecuteTask; print('ok')"`. Run this whole sequence up front in any session that will generate timings. **UPDATED 14 Dec 2026 — the default `python3` is now 3.13, which BREAKS the sequence above; install aeneas under PYTHON 3.11 instead.** Three things changed: (a) `setuptools==65.5.0`'s `pkg_resources` calls `pkgutil.ImpImporter`, removed in Python 3.12, so step (4) makes ANY build fail on 3.13 with `AttributeError: module 'pkgutil' has no attribute 'ImpImporter'`; (b) `apt-get install libespeak-dev` now fails with `Unable to locate package` until `apt-get update` is run first (the container ships stale package lists); (c) **`libespeak-dev` gives you the headers but NOT the `espeak` CLI binary, which aeneas shells out to at alignment time** — without `apt-get install -y espeak` it imports fine and then fails on the first real task, so an import check alone is NOT enough. Working sequence on this container (ffmpeg was already present, so the libcaca0 pin was not needed): `apt-get update` → `apt-get install -y libespeak-dev espeak` → `/usr/bin/python3.11 -m pip install --break-system-packages numpy "setuptools==65.5.0" wheel requests` → `/usr/bin/python3.11 -m pip install --break-system-packages --no-build-isolation aeneas` (`--no-build-isolation` is what makes it use the pinned 65.5.0 instead of fetching a modern one) → `--upgrade setuptools` → patch `wavfile.py` as above. **Then run the timings with `/usr/bin/python3.11 generate_timings.py <folder_id>`, NOT plain `python3`.** Verify with a REAL alignment, not an import: synth a 2-line clip with `espeak -w raw.wav -f t.txt`, convert with `ffmpeg -ac 1 -ar 16000`, and run an ExecuteTask over it — it should return two fragments with sane timings.
- **Whisper fallback (BANNED for final output)**: Whisper proportional alignment exists in `generate_timings.py` only as an emergency last resort. It is NOT to be used for shipped videos — see the aeneas non-negotiable rule above. Fix aeneas instead.
- **Google OAuth 7-day expiry**: Drive refresh tokens expire every 7 days when the Google Cloud app is in **Testing** mode. Fix once and permanently: Google Cloud Console → APIs & Services → OAuth consent screen → Publish App. After publishing, run `python3 setup_auth.py` one final time — the new refresh token will never expire.
- **token.json — PERMANENT setup + restore (9 Nov 2026, NON-NEGOTIABLE: never use the AI Studio project for OAuth)**: token.json is gitignored, so a container rebuild DELETES it (it is not "expired" — it is gone). The permanent fix is to mint all tokens from the **published** Claude project `claude-494714` (project number `1092622006045`), whose OAuth consent screen is **"In production"** → refresh tokens NEVER expire. Do NOT use the AI Studio project `gen-lang-client-0019863842` (client `337019326288-...`) — it is stuck in "Testing" → 7-day expiry + privacy-policy publishing friction. **Current permanent client (Desktop, redirect http://localhost): `1092622006045-kh0nrrq18kpm3vumvo0kq7sajukkh5e8.apps.googleusercontent.com`.** Drive + YouTube must be authorised SEPARATELY (mixing Drive + YouTube scopes in one consent throws "Service unavailable / not available for your account"): Drive scope → sign in as **Shamim Ali (mohammedshamim@gmail.com)** personal account (Drive lives there) → save as `refresh_token`; YouTube scopes (`youtube` + `youtube.force-ssl` + `yt-analytics.readonly`) → sign in as the **Monkey Finance** brand account (= the Monkey See Money channel `UCNapxe8BuK16Nkl3d9Lxp8A`) → save as `youtube_refresh_token`. Always verify channel == "Monkey See Money" after. **RESTORE (fastest, no OAuth dance needed because refresh tokens are permanent): Sham keeps a local copy of token.json on his laptop — on any future wipe he just re-attaches that file and we rebuild instantly.** Secondary backup: `_secrets/token.json.backup` in the Monkey See Money Drive root (folder `1A7wrN7I866WHDYqRd5oHmQPIsrBgr3gj`) — but reading it is circular (needs Drive creds), so the local re-attach is primary. token.json also needs `gemini_api_key` + `gemini_tts_api_key` (from AI Studio) for TTS/image/transcript — these are NOT needed for ffmpeg re-renders.
- **Google Doc export BOM**: When exporting a Google Doc as plain text (`export?mimeType=text/plain`), strip the UTF-8 BOM with `.lstrip('﻿')` after `.decode('utf-8')`. Without this, scene-splitting logic fails on the first scene.
- **Re-run aeneas after every TTS regeneration**: Any time `run_tts.py` produces a new `narration.mp3`, aeneas MUST be re-run (`python3 generate_timings.py <folder_id>`) before video assembly. The old `audio_timings_new.csv` will be misaligned with the new audio length — never reuse it.
- **YouTube Analytics API — NOW ENABLED + AUTHORISED (26 Oct 2026)**: Enabled in the OAuth project (project NUMBER 1092622006045 = project ID `claude-494714`, the "Claude" project — NOT "Gemini Paid - MonkeySeeMoney" which is only for Gemini keys). `setup_youtube_auth.py` now requests the `yt-analytics.readonly` scope (alongside youtube + youtube.force-ssl) and the youtube_refresh_token was re-authed on Monkey See Money with it. Query: `GET https://youtubeanalytics.googleapis.com/v2/reports?ids=channel==MINE[&filters=video==VIDEO_ID]&startDate=&endDate=&metrics=views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage` (+ subscribersGained,subscribersLost for the channel). **CRITICAL LIMIT: thumbnail impression CTR is NOT available via ANY API — `impressions`/`impressionsClickThroughRate` return 400 "Unknown identifier". Impressions + CTR are Studio-only (Studio → Analytics → Reach). Never claim an API CTR figure; report retention (averageViewPercentage) from the API and point to Studio for CTR.** Retention is the key signal, especially for Shorts. First read (last 30d channel): views 632, avg view duration 152s, averageViewPercentage 44.85%.
- **vidIQ thumbnail SCORING is blocked from this container (28 Nov 2026)**: `vidiq_score_thumbnail` needs the image in the vidIQ library, and `vidiq_upload_image` hands back an upload URL on `mcp.vidiq.com`, which the egress proxy REFUSES (403 connect_rejected). So thumbnails cannot be machine-scored here — do NOT quote a vidIQ thumbnail score. Title scoring (`vidiq_score_title`) works fine because it goes through the MCP server, not a direct PUT. Rely on Studio Test & Compare for real thumbnail CTR; it is better data than a model score anyway. (Allowlisting `mcp.vidiq.com` on the environment would unblock it if thumbnail scoring is ever wanted.)

## Images & prompts

- **KB sample image**: Use file ID `17FRRCFFkVRQUuSC8t7fsPEmjSEgzd88p` from the S&P 500 vs Stocks episode for future KB sample generation.
- **Image prompts only — video prompts file deprecated**: `05-video-prompts.txt` is no longer generated. Stage 4 produces only `04-image-prompts.txt`. Do not generate, save, or reference `05-video-prompts.txt` going forward.
- **NO whiteboard frame/border in images — must be in the PROMPT TEXT (Sham, 23 Oct 2026)**: Flow reads "whiteboard animation style" literally and draws an actual whiteboard with a grey rounded-rectangle frame/edge around the image unless explicitly told not to. The no-frame rule existed in the skill notes but was NOT in the generated prompt, so it never reached Flow. FIX: every prompt's opener now reads "Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners." (baked into image-prompts SKILL.md). If a batch still comes back framed, the deterministic rescue is to crop ~5.5% off each edge before assembly (content sits in the central 60% so this is always safe) — crop originals, keep the aspect ratio, re-upload loose, re-assemble.
- **Flow policy rejections — AVOID THESE PROMPT PATTERNS (Sham hit it on the salary episode, 15 Dec 2026)**: Flow refused scene 53 ("Aisha laughs out loud, head tipped back, one hand on her stomach… Monkey holds a small mirror up toward her"). Flow does not say which phrase tripped it, but two patterns in that prompt are the usual suspects and NEITHER is ever needed: (1) **TORSO/ANATOMY words attached to a person** — stomach, chest, belly, waist, torso, thigh, hip, skin, bare, body; (2) **an object held or aimed AT a person**, especially at their face (a mirror held up toward her). RULE: describe emotion through FACE and HANDS only ('mid-laugh with a wide grin, eyes crinkled, one hand raised in a dismissive wave'), and point props at OBJECTS not people (a magnifying glass over the speech bubble, not a mirror at her face). Also avoid **depicting children** (use a labelled family icon, never 'two small child figures') and reword harmless words a naive keyword filter may still catch ('dead centre' -> 'exactly at the centre'; 'Monkey tears a payslip' -> 'rips'). **SCAN EVERY PROMPTS FILE FOR THESE BEFORE HANDOFF** — a regex sweep over the finished `04-image-prompts.txt` for anatomy / aimed-object / child / distress words takes seconds and beats Sham hitting a refusal 53 images into a 133-image Flow batch. On this episode the sweep found 4 more live risks after the reported one (62 mirror, 89 'chest out', 113 'hand on her chest', 54 'child figures') plus 2 false positives. Fold the sweep into the image-prompts skill's Pass 3 quality edit.
- **Monkey article rule**: Always write "Monkey" not "A monkey" in image prompts. Never use the indefinite article before monkey.
- **Image prompt format — ALWAYS invoke the mf-3-images skill**: Never write image prompts without invoking the skill first. The correct format is: `N 2D colourful whiteboard animation style. (N = consecutive scene number 1, 2, 3 …, never section-based like 3.12) Clean white background. All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges. 16:9 widescreen aspect ratio, landscape composition. [scene description] Bold colourful hand-drawn illustration.` — all in ONE paragraph, blank line between scenes, NO "Scene N:" headers, NO section labels. The monkey is the recurring brand mascot — use it in many scenes as narrator/guide (target ~60–80%), with extra prominence on scene 1 (hook) and the final scene (sign-off). Write just "Monkey" (capital M, no article) — NEVER specify a suit colour; the generator keeps the look consistent. Leave ~20% of scenes monkey-free (stat/data dominant). Stats MUST be written explicitly on canvas. End every prompt with "Bold colourful hand-drawn illustration." (The green suit is specified ONLY on the thumbnail, as the brand identifier — scene prompts just say "Monkey".)
- **Flow instruction header on EVERY image-prompts file — standing rule (Sham, 23 Oct 2026)**: Every `04-image-prompts.txt` (and the Short's `short-image-prompts.txt`) must START with a Flow instruction header before the prompts: (1) create each image using the character references provided (Monkey mascot + named chars), keep on-model; (2) generate in BATCHES OF 10 scenes; (3) after each batch rename images to match the scene number at the start of each prompt (001_, 002_ … zero-padded with episode slug); (4) £ only, never $/€; (5) aspect ratio (16:9 main / 9:16 vertical Short). Follow with a `===` divider line, then the numbered prompts. Baked into mf-3-images SKILL.md. The header is the ONLY allowed non-prompt text in the file.
- **Image sort — leading number must come first**: `create_video_kb.py` sort_key always tries the leading `NNN_` prefix before any trailing number. If an image filename has a timestamp suffix (e.g. `_202606181752.jpg`), the trailing regex would extract that huge number and sort the image to the wrong position. Leading prefix is the authoritative sort key. The sequencing validation also hard-stops if the first sorted image is not `001_`.
- **No celebrity names in image prompts — non-negotiable**: Never mention any real person's name (celebrity, politician, CEO, public figure) in any image prompt or scene description. Reference the role/concept instead (e.g. "a tech billionaire", "a rocket launch", "a company founder"). AI image generators will reject prompts containing real names and block scene generation.
- **Character appearance rule**: In **scene image prompts** (`04-image-prompts.txt`) — never describe clothing, hair, or physical appearance. Only describe action, props, and facial expression. In **character reference one-liners** (`00b-character-references.txt`) — appearance IS described, because that is specifically where visual identity is established. The distinction: reference file defines the look once; scene prompts use the character by name and action only.
- **Character facial expressions — mandatory**: Every named character scene must specify a contextually appropriate facial expression. Match the emotion of the narration: anxious/worried for bad scenarios, confident/relieved for wins, surprised/concerned for reveals, thoughtful/pleased for realisations. A scene with a named character and no expression note is a failed prompt.
- **Direct API image generation (reference-anchored) — can replace the manual Flow/Grok step**: The Gemini image models are available from this server via the Gemini API (`GET /v1beta/models` lists `gemini-3-pro-image` (best quality), `gemini-3.1-flash-image`, `gemini-2.5-flash-image`). Call `POST /v1beta/models/gemini-3-pro-image:generateContent?key={gemini_tts_api_key}` with `generationConfig.responseModalities:["IMAGE"]`; the response image is base64 in `candidates[0].content.parts[].inlineData.data`. **KEY: these models accept a reference image as an input part** (`{"inline_data":{"mime_type":"image/webp","data":"<b64>"}}` alongside the text prompt) and keep the subject on-model — this is what Flow was doing. Workflow: for each scene, pass the scene prompt from `04-image-prompts.txt` PLUS the relevant anchor(s) from the Character References folder (the monkey mascot for monkey scenes, the named character sheet for character scenes). Proven on Gold vs Silver: Emma + the green-suit mascot both came out perfectly consistent. Add an explicit "coins are plain polished metal, NO $/€ symbols; UK £ only" line when coins/currency appear (text-only runs added $ and € on their own). This means Claude CAN generate the full scene set end-to-end without Sham doing images manually — gate on Sham's approval of a sample first before committing a full set. **COST REALITY (decided): Flow is the DEFAULT, not the API.** Flow's own image generation uses the SAME engine (Nano Banana = these Gemini image models) and is FREE inside Sham's Google subscription, whereas the API costs ~$0.13/image (~$17/episode on Pro, ~$5 on Flash). Same model, so no quality upside to paying. **HARD RULE (Sham, 21 Oct 2026): NEVER generate images via the API. Period — unless Sham explicitly says so in that same message.** Default image workflow is ALWAYS: Sham generates in Flow himself; Claude's only job is to hand him the prompt(s) to paste into Flow. Do not generate via API, do not run a test batch, and do not repeatedly offer the API as an option (one mention is enough if truly stuck). The API route is a dormant fallback that stays off unless Sham turns it on explicitly. **SHORTS-API PRE-AUTH PAUSED (Sham, 21 Oct 2026): Sham will generate the Short images himself in Flow for now — he was not happy with Flash API output (characters drifted off-model / looked random, because Flash holds reference likeness far less reliably than Pro). So revert to: Sham generates Short images in Flow (same as the main video); Claude only hands over the vertical prompts. LESSON: for CHARACTER-heavy frames, Flash is NOT good enough — character fidelity needs Pro (`gemini-3-pro-image`), not Flash. If Shorts-API is ever re-enabled, use PRO + refs, not Flash. (Superseded earlier note that said Shorts MAY auto-generate on Flash.)** Keep Shorts to ~8–10 scenes (cost ~35–40p), anchor each vertical image to the Sarah/Tom/Monkey references, enforce £-only + vertical-fill, name `001_`…`00N_`, and show Sham the finished Short before scheduling. **SAMPLE-FIRST, ALWAYS (Sham, 21 Oct 2026): before batch-generating ANY image set via the API, generate ONE sample image first, VIEW it, and confirm it's right — correct composition, no white space, on-model, £-only — adjusting the prompt until it is. Only then batch the rest. Get it right first time; the assembler's trim+centre is a safety net, NOT the primary fix. Never fire a whole batch blind.** This exception covers the Short ONLY — the main long-form video stays Flow/manual (Flow-only unless Sham explicitly asks in that message). **SHORTS WHITE-SPACE FIX (standing): vertical Nano/Flash images tend to cluster content in the top ~half and leave an empty bottom. Fix it two ways — (1) DETERMINISTIC: the Short assembler must auto-trim each image to its non-white content bounding box, then centre+scale it onto the 1080x1920 canvas with even margins (kills any white space regardless of model layout); (2) PROMPT: do NOT say "fill the frame" (that causes top-clustering) — say "single centred composition, subject vertically centred with balanced margins top and bottom".** The genuinely reusable win is the Character References folder — feed those anchor images INTO Flow for the same locked-in character/mascot consistency.
- **API image generation — DEFAULT TO FLASH + sample-first (Sham, 24 Oct 2026, SUPERSEDES the earlier "use Pro for character frames" guidance)**: The API route stays OFF by default (Flow is the default; NEVER use the API unless Sham explicitly says so that same message). But WHEN Sham does ask to use the API: (1) default ALL images to the FLASH model `gemini-2.5-flash-image` — do NOT use Pro unless Sham explicitly says "Pro" in that message. Flash holds the Tom/Aisha refs acceptably and is ~1/3 the cost (~$0.039/img vs Pro ~$0.13; ~$4.70 vs ~$15.60 per ~120-img episode). (2) ALWAYS generate a COUPLE of sample images first (anchored to the character refs), send them to Sham, and WAIT for his sign-off before batching the rest. This sample-first-then-batch rule applies ONLY on the AI-generation route, not Flow. KNOWN FLASH QUIRKS to watch on review: it can let the whiteboard frame creep back (reinforce the no-frame opener) and may drop fine detail (coins, arrows) / soften the line style — fix in the prompt and re-sample if it matters. Still pass the reference anchors (Monkey/Tom/Aisha/etc.) and keep £-only + no company names. **RATE LIMITS — CORRECTED (Sham's dashboard, 26 Oct 2026): the Flash image model (Nano Banana / gemini-2.5-flash-image) Tier-1 limit is 500 RPM / 500K TPM / 2000 RPD — ENORMOUS. Sequential gen uses <1% of it, so the old "batches of 10 + 60s" was massively over-cautious (it turned a ~3-min job into ~30 min). The 24 Oct throttle was almost certainly the monthly SPEND CAP (RESOURCE_EXHAUSTED), not RPM — and sleeps do nothing for a spend cap. `gen_images_api.py` now defaults to `--batch 25 --sleep 1` (a tiny courtesy pause), ~10x faster. Only real limits to respect: 2000 images/day (RPD), 500/min, and the monthly spend cap. Pro/thumbnail model (Nano Banana Pro) = 20 RPM / 250 RPD; TTS = 10 RPM / 100 RPD.** **THUMBNAILS — SHAM CREATES IN FLOW (Sham, 30 Oct 2026, SUPERSEDES the earlier "thumbnails may use Pro API without asking"): the thumbnail is made by Sham in Flow, same as scene images. Claude's only job is to write `07-thumbnail-prompt.txt` using the LOCKED thumbnail template (monkey host on the left + full-face headroom + black setup line + white-on-red punch box + ONE simple visual + one arrow + one £ number + "BACKGROUND: plain solid white" — the exact word "plain solid white" is what kills Flow's sunburst/gradient) and hand it over. Sham attaches `Monkey.webp` + sets 16:9 in Flow. Do NOT generate the thumbnail via the API by default — API/Pro (`gemini-3-pro-image`) is a FALLBACK only when Sham explicitly asks that same message. Full locked template lives in the seo-thumbnail skill's PROMPTS.md.**
- **API image aspect ratio — PASS imageConfig, don't rely on text (Sham/Claude, 25 Oct 2026)**: Both `gemini-2.5-flash-image` and `gemini-3-pro-image` HONOUR `generationConfig.imageConfig.aspectRatio` (e.g. "16:9" or "9:16"). A text-only "9:16 vertical" instruction is IGNORED by Flash — it returns 16:9 (1344x768) landscape, which then sits as a small band with big white bars in a vertical Short. ALWAYS set imageConfig.aspectRatio="9:16" for Short images (gives 768x1344 portrait that fills the frame) and "16:9" for main/thumbnail. 
- **API images RIGHT FIRST TIME — use gen_images_api.py with built-in validation + auto re-roll (Sham, 25 Oct 2026, NON-NEGOTIABLE)**: When Sham authorises the API route, NEVER hand-roll a one-off gen script again. Use the committed `gen_images_api.py`. It enforces everything that previously caused rework, so images come out right first time: (1) REQUEST always sets `generationConfig.imageConfig.aspectRatio` ("16:9" main/thumbnail, "9:16" Short) — never relies on prompt text (this caused the 22 square salary images); (2) every prompt gets the pure-white opener + £-only line + character-ref anchors as input parts; (3) each returned image is VALIDATED before saving — wrong orientation / square / aspect<1.4, or a pervasive grey wash (whitest corner <232) triggers an in-place RE-ROLL (up to 2 retries) so bad frames never reach assembly; (4) a whiten pass (flatten ≥234 to pure #FFFFFF) runs on save as a deterministic safety net; (5) batches of 10 then `sleep(60)`; (6) `--thumbnail` forces Pro + 16:9. Any image that fails validation after retries is printed in a "need manual review" list at the end — review those before assembly. Usage: `python3 gen_images_api.py <prompts_file> <out_dir> --slug X --aspect 16:9 --anchors Monkey-mascot.webp,Sarah.webp`. The validation thresholds were tuned so a GOOD thumbnail (content near corners) still passes — only genuine defects re-roll.
- **Monkey green-suit drift on Flash — reinforce the outfit in TEXT (Sham, 26 Oct 2026)**: On the API/Flash route, some monkey scenes lost the green suit (came out grey/blue/brown) DESPITE passing the Monkey.webp anchor. Cause: Flash holds a reference image loosely (Pro is much tighter), our scene prompts deliberately say just "Monkey" with NO suit colour (a rule built for Flow's strong anchoring), and multi-anchor scenes (Monkey+Tom+Sarah) split the model's attention — so Flash improvises the suit colour. FIX: `gen_images_api.py` now injects a `MONKEY_LINE` on every image ("the Monkey ALWAYS wears its signature bright GREEN suit + green tie + gold M badge, never another colour"), putting the colour in the TEXT where Flash listens reliably, on top of the anchor. (Flow doesn't need this — its anchoring is strong — so the scene-prompt rule "never specify suit colour" still stands for Flow; the green suit is enforced only via this injected line on the API route.) If fidelity still matters on a character-heavy episode, use Pro for scenes.
- **NO multicoloured / rainbow on-canvas text — single solid colour only (Sham, 26 Oct 2026)**: AI image models (Flash especially) love rendering on-canvas words/numbers/arrows in rainbow or per-letter different colours (e.g. "£440,000", "FULL VIDEO BELOW", "NEXT ONE"). Sham finds it gimmicky and childish. RULE: all text/labels/numbers/arrows on canvas must be a SINGLE solid colour — bold BLACK by default, or bold RED only for a key stat/warning. Never rainbow, never per-letter colours. Baked into `gen_images_api.py` as `TEXT_LINE` (injected on every API image) and into the mf-3-images skill opener (so Flow prompts carry it too).
- **Flash scrambles multi-number labels — keep labels minimal (25 Oct 2026)**: Flash hallucinates when asked to write several different numbers on one object (e.g. a 5-rung salary ladder came out "£100k+/£25k/£35k/£50k/£78k", wrong + out of order). For a scene needing a labelled ladder/scale in a Short, ask for only TWO labels (bottom + top, e.g. '£18k' and '£100k+') and explicitly say "do not write any other numbers". Re-roll if scrambled.
- **Image gen start-cleanup — prevents stale cross-episode images (Sham, 1 Nov 2026)**: `gen_images_api.py` now `shutil.rmtree(out_dir)` at the START of every run (skipped only for `--only` scene regens), so a reused scratchpad output dir can't carry a PREVIOUS episode's frames into a new run. Real incident: `img_main/` still held 137 `001_mortgage.jpg…` files and a wrapper that globbed `*.jpg` for upload would have pushed the Mortgage images into the £5-a-day episode. Clean-at-START beats clean-at-end (an interrupted/crashed run leaves junk; starting clean is deterministic). Defensive second layer: any upload wrapper should glob by the exact `NNN_<slug>.jpg` for THIS episode, never a blanket `*.jpg`. Also use a per-episode out dir where practical.
- **gen_images_api `--thumbnail` fought the v3 dark standard — FIXED (28 Nov 2026)**: three real defects found the first time a v3 thumbnail was generated through the script. (1) `validate()`'s grey-wash rule (`whitest corner < 232 -> re-roll`) was written for WHITE-background scene art, so it rejected every CORRECT dark thumbnail — it burned 3 Pro re-rolls then saved anyway with 'VALIDATION FAILED'. The check is now INVERTED in thumbnail mode: a dark thumbnail must have dark corners, and it re-rolls when the model reverts to a white/light background (the actual v3 failure mode and the channel's proven CTR killer). (2) `whiten()` (flatten >=234 to pure #FFFFFF) is now SKIPPED on thumbnails — right for white scene art, wrong on a dark thumbnail. (3) `--thumbnail` read the WHOLE file as ONE prompt, silently fusing several Test & Compare variants into a single image; it now parses a numbered multi-prompt file and writes `thumbnail.jpg`, `thumbnail-2.jpg`, … so a variant set generates in one run. Also the startup banner printed the unused Flash default while line 154 hardcodes Pro — it now reports the model/aspect actually used. LESSON: when a standard flips (white -> dark), AUDIT THE VALIDATORS BUILT FOR THE OLD STANDARD; a validator silently fighting the new rule looks like a model problem.

## Thumbnails

> **CURRENT STANDARD = v4 PACKED-WHITE** (Sham, 15 Dec 2026). The bullets below
> are the full history and they CONTRADICT each other by design — v2 (white ok)
> → v3 (never white) → 15 Dec correction (the colour ban was an overreach)
> → v4 (packed-white is the default). **Read the v4 bullet and the 15 Dec
> CORRECTION bullet; treat the v3 "NO WHITE BACKGROUND" bullet as superseded
> on colour only — its layout guidance still stands.** The binding summary is
> in CLAUDE.md.

- **Thumbnail in Drive**: Name the thumbnail file "thumbnail" in the episode folder. upload_youtube.py will find it and upload it automatically alongside the video.
- **Thumbnail style v2 — bold black & red, FULL-BLEED (NEW STANDARD, supersedes clean-white whiteboard)**: Old white-background whiteboard thumbnails vanish against YouTube's white feed and were killing CTR. New standard copies proven finance-YT formula (Wealth Logic): FILL the frame with large imagery + big text so little background shows (white/light bg is fine IF mostly covered; the killer is EMPTY white space, not white itself; no borders/frames), bold BLACK setup text + RED danger word/number (3-4 words, ADDS a hook not repeats title), green-suit monkey drawn BIG (upper-body ~40% frame, exaggerated expression + gesture) — VARY the expression/pose each thumbnail to fit the video (thoughtful chin-stroke, shocked jaw-drop, excited fist-pump, stern finger-point, curious head-tilt), NEVER default to the same two-handed shrug every time, plus a red crashing arrow and/or scary number. Updated in seo-thumbnail skill (THUMBNAIL.md, PROMPTS.md, SKILL.md). NEVER spoil the verdict on a comparison thumbnail — pose the question, don't answer it: both options look equally appealing, no green-up/red-down, tick/cross or 'loser' tag that reveals the winner (keep the curiosity gap). Always use Studio Test & Compare with 2-3 variants.
- **Thumbnail text = CLEAN BOLD TYPOGRAPHIC, not hand-drawn marker (NEW STANDARD — Sham, 23 Oct 2026)**: Sham wants thumbnail text to match proven finance-YT thumbnails (Wealth Logic style): "CLEAN BOLD HEAVY SANS-SERIF BLOCK CAPITALS (Impact/Anton-style condensed poster font), crisp and typographic, NEVER hand-drawn marker, sketchy, outlined or scribbled". Setup words SOLID BLACK; the punch word/number EITHER solid bright red OR (preferred) WHITE caps inside a SOLID BRIGHT RED highlight rectangle. ONE setup line + ONE punch line, huge, dominating the upper half, no outline/glow. The ILLUSTRATION stays hand-drawn cartoon — only the TEXT is typographic. (This supersedes the earlier "thick solid red MARKER" wording — it's sans-serif type now, not marker.) Baked into seo-thumbnail PROMPTS.md.
- **Thumbnail mime type**: Thumbnails may be PNG not JPEG. upload_youtube.py now reads the actual Drive mimeType and sends the correct Content-Type header. Do not hardcode `image/jpeg`.
- **Competitor title/thumbnail intel — Damien originates, Toby follows (27 Nov 2026)**: On the S&P-vs-Global topic, Damien published "S&P500 vs Global Index - Don't get it wrong!" on 7 Aug 2023 (421k); Toby published the near-identical "The S&P 500 vs Global - Don't Make the Wrong Choice" on 1 Feb 2026 (248k) — 2.5 years later. Same pattern on the crash theme (Damien 4 Nov → Toby 20 + 25 Nov). **So watch DAMIEN for what's coming next; Toby is a lagging indicator.** THUMBNAIL DNA both use on comparison videos: a hard SPLIT background (US flag vs globe/Earth), a LARGE human face dead centre, and either just two big contrasting numbers with arrows (Damien: −18% red ↓ / +24% green ↑) or 3–4 words max in a highlight box (Toby: black text on a YELLOW box). NEITHER ever uses a white background — independent confirmation of our v3 dark-thumbnail standard. ADOPT for comparison episodes: the split-background device + minimal text; consider testing a YELLOW highlight box (Toby's proven choice on dark navy) against our RED. DO NOT copy their "Don't get it wrong" title hook — we'd be third in line behind Damien and Toby; match their short punchy dash-clause STRUCTURE but lead with our own differentiated reveal.
- **THUMBNAIL STANDARD v4 — PACKED-WHITE WEALTH LOGIC LAYOUT IS THE DEFAULT (Sham's instruction, 15 Dec 2026: "ensure moving forward, you follow this pattern to copy wealth logic"). This supersedes the v3 dark standard for all future thumbnails unless Sham asks for dark on a specific episode.** The recipe, the reasoning and the full template live in the seo-thumbnail skill's PROMPTS.md (v4 section at the top). The short version: pure white but the frame PACKED edge to edge with no bare areas; MASSIVE black condensed caps across the top ~45% with the punch line WHITE in a solid RED box; Monkey floor-to-ceiling down one third; a LABELLED bottom band on dark navy plates (BOTTOM 10% / LOWER 25% / MEDIAN / UPPER 25% / TOP 10% style — unlabelled silhouettes communicate nothing, which is exactly what our earlier thumbnails got wrong); one thick curved red arrow; Union Jack + pale landmark silhouette; label plates carry WORDS ONLY with the single £ figure in the red box (sidesteps number scrambling); specify plain banknotes with no portrait. **TOOLING: `gen_images_api.py --thumbnail` now DEFAULTS to this packed-white mode — no flag to remember; `--dark` opts back into v3, and `--light` is kept as an accepted no-op.** Always READ every rendered word before shipping: Pro dropped 'TO' from a red box on the first roll. First use shipped as the salary episode's live thumbnail.
- **upload_youtube.py picked the thumbnail by a `contains` match — FIXED (15 Dec 2026)**: line ~489 took the FIRST image in the episode folder whose name merely CONTAINED "thumbnail", so once a folder held Test & Compare variants (`thumbnail-variant-b`, `-c`, `-d`, …) the live thumbnail was decided by whatever order Drive happened to return — it could silently ship a rejected variant. It now prefers an EXACT basename match on `thumbnail` (extension ignored) and only falls back to a contains-match when no exactly-named file exists. CONVENTION this depends on: the live thumbnail is always the file named exactly `thumbnail`; every other candidate must be named `thumbnail-variant-…`. Verified against a simulated 4-variant folder and against the real salary-episode folder (picks `thumbnail`).
- **⚠️ CORRECTION (15 Dec 2026, Sham challenged this and was RIGHT — read before applying the v3 note below): "NEVER white" is NOT supported by competitor evidence.** I pulled and VIEWED the actual thumbnails of the two biggest performers on our exact topic. **Wealth Logic's 640,227-view salary-ranking winner has a WHITE background** (giant black caps + white-on-red highlight box + line-art cartoon character + a labelled money-stack ladder). **Damien's 477,921-view UK version of the same topic is DARK NAVY with a real human face and literally ZERO text.** Two opposite treatments, same topic, both huge — so background colour is not the causal variable, and the v3 claim that white was "the channel's #1 growth blocker" was an overreach: it was inferred from our own 1.3–2.7% CTR, measured at near-zero impressions, which cannot carry that conclusion. **What the winners actually share is FRAME FILL and TEXT SIZE, not colour**: Wealth Logic's white is almost entirely covered (text ~45% of frame height running edge to edge, character floor-to-ceiling, illustrated band across the bottom — barely any bare white visible), and his ranking thumbnails make the ranking device LITERAL and LABELLED (five money stacks tagged BOTTOM 10% / LOWER 25% / MEDIAN / UPPER 25% / TOP 10%), so a viewer can place themselves in under a second. The original v2 note had this right — "the killer is EMPTY white space, not white itself" — and v3 over-corrected into a colour ban. **REVISED RULE: dark full-bleed stays the DEFAULT (it is a safe, legible choice and differentiates us in a UK feed), but white is explicitly PERMITTED when the frame is packed edge to edge in the Wealth Logic manner. The non-negotiables are: no empty background of any colour, text large enough to read as a thumbnail, and any ranking/comparison device drawn with REAL LABELS AND NUMBERS rather than generic silhouettes.** Keep in mind the 14 Dec board note: at 15 subs and 6–47 views per long-form there are nowhere near enough impressions for any thumbnail choice to be validated here, so do not spend heavily on thumbnail iteration — topic/format selection is the binding constraint. **TOOLING: `gen_images_api.py --thumbnail --light` (added 15 Dec) generates the packed-white style** — it swaps in a packed-white background line and a black-caps / white-on-red-box text line, and uses a permissive validator that only re-rolls if the model reverts to dark. Without `--light` the script still enforces the dark v3 standard, so never try to coax a white thumbnail out of plain `--thumbnail`: the inverted validator will fight it and burn Pro re-rolls. **PROVEN RECIPE for the packed-white layout (first use 15 Dec, both variants clean first time apart from one dropped word): MASSIVE black condensed caps on line 1 + white caps in a solid red box on line 2 together filling the top ~45%; Monkey floor-to-ceiling down the left third; a bottom band of five rising £-note stacks on dark navy label plates reading BOTTOM 10% / LOWER 25% / MEDIAN / UPPER 25% / TOP 10%; one thick curved red arrow; a Union Jack and a pale Parliament silhouette. Label plates carry PERCENTAGE WORDS ONLY and the single £ figure lives in the red box — this sidesteps the multi-number scrambling quirk entirely. Specify "plain generic banknotes showing only a £ symbol and no portrait of any person", or the model draws the monarch's portrait on them. Pro still occasionally drops a small word from a text string, so READ every word of the rendered text before shipping and re-roll on a typo.** Original v3 note follows for reference:
- **Thumbnails: NO WHITE BACKGROUND — DARK full-bleed is the new standard (data-proven, 26 Nov 2026, SUPERSEDES the v2 "white is fine" note)** *(see the 15 Dec correction immediately above — the colour ban is withdrawn; the rest of this note stands)*: Real Studio CTR data proved the clean WHITE-background thumbnails were the channel's #1 growth blocker — CTR stuck at **1.3–2.7%** (the floor; a video needs ~4%+ to earn more impressions, and ours plateaued because the thumbnail failed the click-test). White thumbnails vanish against YouTube's white feed. NEW LOCKED STANDARD (rebuilt + verified far stronger): **FULL-BLEED single DARK/saturated background** edge to edge (deep navy, charcoal, teal, maroon, purple — NEVER white); a **BIG close-up green-suit Monkey face filling ~40–45%** with an exaggerated expression matched to the video (worried, shocked, curious, pointing); **TWO short stacked lines of bold condensed caps, both WHITE** (setup) with the punch line WHITE inside a solid RED box (NOT black — black is invisible on dark); ONE small £ visual, £-only, single-colour text, no $ /€. Baked into seo-thumbnail PROMPTS.md + SKILL.md (v3). **AUTOMATION**: thumbnails are generated via `gemini-3-pro-image` + Monkey.webp anchor (aspectRatio 16:9) and set live via the YouTube `thumbnails.set` API — NO Flow/manual step needed. Deployed 26 Nov to the 7 best videos (Annuity yLurssP98bg, Gold Wvc7R9xXaMY, Rent xMNH7IbnieQ, EV SSx1azBbc0c, AI ETF JS3hdxDhQ4g, Cash ISA lB5opl7lE_w, Salary nTTHaqtD2AI). MEASURE: CTR is Studio-only (not in any API) — check Studio → Reach in ~2 weeks; if it clears 4%, roll the dark style to the remaining videos. The weekly Monday review should track these videos' views as the automatable proxy.

## Script & scene structure

- **Scene splitting**: Narration script scenes are separated by blank lines — never split by word count or sentence count.
- **Titles — mirror Wealth Logic's proven templates (keep UK)**: Structure titles like Wealth Logic's (they're proven) but never copy verbatim. Comparison: `[A] vs [B] UK — Which One Will Actually Make You More Money?` / `Only One Is Right For You`; 3-way names all three (Day Trader vs Swing Trader vs Index Investor — The Real Math UK). Warning: `Don't [X] Until You See This (UK)`. Explainer: `If You Don't Understand [X], You Don't Understand Money (UK)`. ALWAYS keep the UK keyword (our SEO edge — they can't rank UK); localise US terms (401k→pension, IRA→ISA, gas→petrol); front-load the keyword in first ~40 chars; keep the curiosity parenthetical. Baked into seo-thumbnail SEO.md.
- **Script style — character-driven**: Scripts perform better with named characters (e.g. Jake and Marcus) rather than abstract "you vs you" comparisons. The Wealth Logic "Real Estate vs Stocks" format (1.48M views) uses two characters to make the emotional journey concrete and followable. Adopt this structure for comparison videos.
- **Fixed character roster — 5 characters, count set by FORMAT (RECONCILED 17 Dec 2026)**: There are exactly 5 named characters used across all Monkey Finance episodes: Emma, Tom, Sarah, James, Aisha. **How many appear is decided by the episode's format, not by preference — a comparison (X vs Y) gets 2 and that is a HARD max; a ranking ("where do you rank?") gets up to 4; a single journey 1; an explainer 0. Hard ceiling 4 in any episode.** The test is how many COMPETING ANSWERS the viewer must hold, not how many bodies are on screen: the 3-way Day Trader video died at 7.7% retention because it asked the viewer to track three rival options and pick a winner, whereas in a ranking format the characters are WAYPOINTS on a single scale, so the cognitive load is far lower (the 4-character salary episode held). Unnamed one-beat figures do not count against the cap; if the narration names them, they do. **The old "never more than 3" cap was lifted by Sham on 14 Dec 2026** for the salary-ranking format; the five-way wording contradiction that lift left behind was reconciled on 17 Dec (see the resolved section below). ⚠️ Sham's `Sarah.webp` and `Emma.webp` reference images look near-identical — never use Emma and Sarah in the same episode until Sarah's ref is redrawn to the CHARACTERS.md spec (auburn curly hair + purple cardigan). Some videos have no named characters at all (monkey only). Never create new characters outside the five. Avoid reusing the exact same combination in consecutive episodes. Full appearance descriptions and standing-pose prompts are in `references/CHARACTERS.md` in the scriptwriter skill folder.
- **Character reference file**: Only create `00b-character-references.txt` if the episode has named characters. If monkey-only, skip it. When characters are used, include one one-liner standing-pose Grok prompt per character (copied from `CHARACTERS.md`), colour identity, scenes they appear in, and usage notes. File named `00b-` so it sorts near the top. Characters are 2D whiteboard animation style — NOT photorealistic. **Each character gets exactly one standing-pose prompt — no action poses, no 4-pose sheets.**
- **Script adaptation workflow**: Find the top-performing competitor video on a topic → extract transcript via Gemini → adapt to UK (swap $ for £, add ISA/CGT/Section 24/stamp duty, change characters/scenarios) → keep the proven emotional beats and structure intact.
- **Script file word counts**: Always include word count in the metadata header of `02-narration-script-structured.txt` AND in the filename/header of the source transcript file (e.g. `00-source-transcript-[channel]-original.txt`). Format: `# Word count: X words` in the header block.
- **Source transcript filing**: Always save the original competitor transcript to Drive as `00-source-transcript-[channel-name]-original.txt` in the episode folder immediately after extraction. Prefix `00-` so it sorts to the top as a reference file.
- **Spoken subscribe CTA & sign-off is MANDATORY in every script (Section 5 of STRUCTURE.md)**: Every narration MUST end with the two-line outro — an earned subscribe ask + warm sign-off, e.g. "If this [payoff], hit subscribe — your money in plain English, no suits, no jargon. That's it from Monkey See Money. See you in the next one." This is a fixed channel convention (all episodes have it). Do NOT omit it when adapting a competitor script that lacks one — the source won't have the CTA, so add it. Missing it = incomplete script. Each outro line is its own scene and needs its own image.
- **Scene format (Wealth Logic style) — correct pattern**: One visual beat = one scene. Word count varies 5–29 words — there is NO fixed target. Short consecutive sentences that share the same visual moment may be grouped. Sham edits scene boundaries directly in the V2 Google Doc; Claude reverse-engineers the structured script and image prompts to match exactly. Never impose a word-count boundary that breaks a visual moment.
- **Competitor transcript is MANDATORY before scripting — NON-NEGOTIABLE**: Before writing a single word of any script, find the top-performing Wealth Logic video on the topic and download its transcript via Gemini API (use `gemini_tts_api_key` — NOT `gemini_api_key`, which hits free-tier quota). Save immediately as `00-source-transcript-wealth-logic-original.txt` in the episode Drive folder. Then adapt from that transcript — never write from scratch when a Wealth Logic video on the topic exists. Skipping this step and writing original scripts is a process failure. The script adaptation workflow (Competitor Adaptation Workflow in the scriptwriter skill) is mandatory, not optional.
- **Trading 212 referral block — standing rule for EVERY long-form description (Sham, 22 Oct 2026)**: Every long-form episode description must include Sham's Trading 212 referral block, placed just before the "Not financial advice" line: `👉 Want to start? I use Trading 212 — it offers both a Cash ISA and a Stocks & Shares ISA with no account fee, so more of your money keeps compounding. Sign up with my link and we both get a free fractional share (worth up to £100) when you deposit at least £1: https://www.trading212.com/invite/4DuUBHsi26P` followed by the disclosure line `(Referral link — if you sign up I may receive a free share, at no extra cost to you.)`. SHORTS DO NOT get this block — long-form only. The referral-disclosure line is mandatory (YouTube/ASA). Baked into seo-thumbnail SKILL.md. If Sham supplies a branded Bitly short link later, swap the raw invite URL for it everywhere. (T212 can't rename the invite code to a brand name — only a custom short link / their invite-only partnerships programme can brand it.)

## Audio, timings & subtitles

- **TTS daily quota**: `gemini-2.5-flash-preview-tts` free tier hits a daily quota after ~13 chunks (~150 words each, ~2,000 words total). Chunks are saved locally to `/home/user/ClaudeCode/tts_chunks/` and the script resumes automatically on re-run — only missing chunks are regenerated. If quota is hit, wait until the next day (resets ~midnight Pacific / ~8am UK) and re-run. Do NOT delete chunk files between sessions. **TTS uses `gemini_tts_api_key` from token.json** (separate paid key) — falling back to `gemini_api_key` only if not set.
- **TTS chunk persistence — mandatory**: This is an ephemeral container. After all chunks are generated for an episode, `run_tts.py` must upload each chunk WAV to a `tts_chunks/` subfolder inside the episode's Drive folder. At the start of any TTS run, check Drive for existing chunks first — download any that exist before generating. This prevents losing chunks to session restarts and avoids wasting quota re-generating audio that was already correct. Never delete chunk files from Drive until the episode is fully assembled and uploaded.
- **Image-creation handoff comes AFTER TTS + timings + SEO — DEFAULT WORKFLOW**: Sham's image generation (Flow/Grok) is the long pole and only blocks Stage 7 (assembly). TTS (`narration.mp3`), aeneas timings (`audio_timings_new.csv`) and SEO depend ONLY on the clean script, not the images. So the order is: Stage 4 produces the image PROMPTS (approval gate, but do NOT ask Sham to generate images yet) → run Stage 5 TTS → Stage 6 aeneas timings + SEO → THEN hand off image creation to Sham. By the time Sham starts generating images, the audio/timings/SEO are already done, so nothing idles and Stage 7 assembly can run the moment the images land. Never ask Sham to start image generation before TTS + timings + SEO are complete.
- **Karaoke subtitles — use PIL not ASS**: ASS `\bord` trick creates a rounded bubble/glow effect, not a clean rectangle. Use PIL (`Pillow`) to render subtitle frames as RGBA PNGs with `draw.rounded_rectangle()` for the green box, then composite as a MOV overlay using `ffmpeg overlay` filter. Font: `LiberationSans-Bold.ttf` at `/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf`.
- **PIL subtitle box positioning**: Use raw `font.getbbox()` values — `bb[1]` = glyph top offset, `bb[3]` = glyph bottom offset from the draw coordinate. Box y1 = `y_text + bb[1] - BOX_PAD_V`, box y2 = `y_text + bb[3] + BOX_PAD_V`. Anchor `y_text = h - SUB_MARGIN_V - max(bb[3])` so the glyph bottom sits at the margin. Never use `bb[3] - bb[1]` for the box bottom — that subtracts the top offset twice and clips the text.
- **Subtitle settings (confirmed working)**: FONT_SIZE=42, PHRASE_LEN=5 words, BOX_PAD_H=14, BOX_PAD_V=7, BOX_RADIUS=6, SUB_MARGIN_V=55. Green colour `(0, 200, 0, 255)`. White text with black stroke_width=2. ALL CAPS. Active word gets green box, rest plain white.
- **generate_timings.py rename bug**: The git rename commit (`eae9490`) deleted the aeneas version and left the old proportional code in place because `generate_timings.py` already existed. Always verify file content after a git rename — don't trust the commit message alone.
- **Flash TTS pace variance — pace-lock is mandatory**: Without intervention, Flash chunks range 145–195 wpm (a 50 wpm swing), producing audibly inconsistent audio. `run_tts.py` includes a `pace_lock()` pass that measures each chunk's wpm and uses `ffmpeg atempo` (pitch-preserving tempo stretch) to slow fast chunks down to the median wpm ceiling. Slow chunks are left at their natural pace — never sped up. Cap is ±35% (0.75–1.0 range; speedup is always skipped). This is automatic — do not remove it.
- **pace_lock's median ceiling was RELATIVE — now capped at an absolute 170 wpm (14 Dec 2026)**: `pace_lock()` slowed fast chunks to the batch MEDIAN, which guarantees internal consistency but says nothing about absolute speed. On the salary episode Flash returned a uniformly fast batch (161–209 wpm, median 188), so almost nothing was slowed and the episode shipped at **178.7 wpm** — vs 164.6 (S&P), 167.4 (£5-a-day), 168.8 (Cash ISA), 171 (Annuity). That is ~7% faster than every other episode, on the most number-dense script we have written. FIX: `ABSOLUTE_WPM_CEILING = 170` and `target = min(median, ABSOLUTE_WPM_CEILING)` — slow chunks are still never sped up. LESSON: a consistency check is not a correctness check; always measure the ABSOLUTE output (`words / (duration/60)`) against previous episodes before accepting narration.mp3, because a relative control can hold a batch perfectly steady at the wrong value. The deterministic repair for an already-generated file is a global pitch-preserving `ffmpeg atempo` on narration.wav (factor = current_duration/target_duration, e.g. 0.9427 → 178.7 to 168.5 wpm) then re-encode and PATCH the same Drive file id so the id stays stable.
- **Flash speaks any text prefix aloud**: Flash cannot follow instructions embedded in the prompt text — it will voice them as narration. `PACE_INSTRUCTION` in `run_tts.py` is therefore Pro-only (gated by `"pro" in TTS_MODEL`). Flash's pace consistency relies entirely on balanced chunking + pace-lock, not on instruction prefixes.
- **short-audio-timings.csv MUST be 8-column (same layout as audio_timings_new.csv)**: `create_short_vertical.py` skips the header and reads `row[6]`=start_seconds, `row[7]`=end_seconds. The columns must be exactly `scene,narration_excerpt,words,duration_seconds,start_time,end_time,start_seconds,end_seconds`. A 4-column Short CSV (scene,start,end,text) throws `IndexError: list index out of range` at the segment-duration line. When writing the Short timings from the aeneas sync map, emit all 8 columns with a header row.

## Video assembly

- **AI video clips pipeline**: `create_video_from_clips.py` was an alternative to `create_video_kb.py` for AI-generated video clips rather than KB-effect images (read a `Videos` subfolder, slowed or trimmed clips to the scene length). **DELETED 27 Dec 2026** — never used on a shipped episode. Recoverable from git history if the channel ever moves to generated clips; do not rewrite it from scratch.
- **Video assembly — always use --subs flag**: `create_video_kb.py` requires `--subs` to burn karaoke word-highlight subtitles into the video. NEVER run it without `--subs`. Command: `python3 create_video_kb.py <folder_id> --subs`. Omitting `--subs` produces a video with no subtitles.
- **Two silent quality downgrades in `create_video_kb.py` — BOTH now hard stops (16 Dec 2026)**: the two "non-negotiable" assembly rules were enforced by nothing but the agent remembering them, and both failure modes produced a *complete video with a clean exit code*, so neither was visible without watching the file. (1) **No timings CSV → equal splits.** Line 584 printed `⚠ No timings CSV found — falling back to equal splits` and then rendered anyway. Equal splits are the worst of the banned fallbacks — worse than proportional — and the whole sequencing-validation block only runs `if timings_file:`, so a wrong image count went unchecked at the same time. Now aborts with exit 1 and prints the `generate_timings.py` command. (2) **`--subs` was a silent default-off**, so forgetting it rendered a subtitle-free episode. Now aborts unless `--subs` or an explicit `--no-subs` is passed. Escape hatches `--equal-splits` / `--no-subs` exist for throwaway test renders only. Both verified to exit 1. `PIPELINE.md` also still documented the assembly command WITHOUT `--subs` — fixed. **LESSON: a warning that is followed by "and then do it anyway" is not a safeguard. If a rule says output is unshippable without X, the script must refuse to produce it, because a clean exit code is what everyone actually checks.**
- **`create_sample.py`**: New script for 30-second preview renders. Flags: `--crossfade` (0.3s dissolve between scenes), `--output=filename.mp4`. Picks scenes from the start of the episode up to ~30s. Use this before committing to a full render to validate KB motion, subtitle style, and transitions.
- **Preferred transition**: Crossfade 0.3s dissolve (`--crossfade`) is the preferred style — smoother than hard cuts without slowing the pace. Hard cuts are the fallback if render time is a concern.
- **Ken Burns was cropping edge text/characters — FIXED (Sham, 6 Nov 2026)**: `create_video_kb.py`'s KB zoom was 20% travel (`KB_SCALE` 1.2), which at peak pan sliced off content the AI placed hard against a frame edge (e.g. the "£1,150,000 (FROM 20, £10 A DAY)" label on the £5-a-day final scene went off the top on the live video). TWO fixes: (1) `KB_SCALE` → **1.08** (8% travel — gentler + more professional); (2) every image is now inset onto a white canvas at `SAFE_FRAC=0.82` via `pad_white_safe()` before rendering — on our white-background art the margin is INVISIBLE, but it guarantees content sits in the central ~82%, inside the ~85% the KB crop always keeps visible. Static-scene aspect pad also changed black→white. Verified at peak pan: a red border touching all 4 edges + top/bottom edge text all survive. The central-60% prompt rule never held on Flash/API images, so this deterministic assembler-side inset is the real safeguard — re-render any future episode with this and nothing crops.
- **Grey background wash was NEVER fixed in the MAIN assembler — FIXED 15 Dec 2026**: `create_short_vertical.py` got `whiten_bg()` back in Oct 2026, but `create_video_kb.py` never did, and `pad_white_safe()` insets every image onto a PURE white canvas — so any frame with an off-white background renders as a visible **grey box inside a white border**, exactly the defect Sham caught on the Shorts. Measured on the salary episode's 133 Flow images: **15 frames below 250 on the whitest-corner test, 11 below 240, worst 208** (95 were a clean 255). The Short's fixed `thresh=238` would have missed most of them. `create_video_kb.py` now has `whiten_bg_adaptive()`, called at the top of `pad_white_safe()`: it measures the ACTUAL background from the 3px border ring (median of the min channel), skips images already ≥250 or below 150 (not white-paper art), applies a levels gain of `255/bg` to lift the paper to white, then flattens ≥248 with a soft ramp from 234. A gain of ~1.13 leaves dark line work dark, so content detail survives — verified by eye on the worst frame (116, bg 227). **LESSON: when a defect is fixed in one assembler, check the other one the same day** — this sat unfixed for six weeks because the Short and the main video have separate scripts.
- **Whitening DEDUPLICATED into `image_prep.py` — and the Short was still broken (16 Dec 2026)**: the 15 Dec fix above left the two assemblers with *different* whitening, so the root cause of the six-week bug — two copies — was never removed. Extracted to **`image_prep.py`**, imported by both; neither may keep a local copy. Measured on synthetic frames, **neither old copy was correct on its own**: on a deep wash (bg 208) `create_short_vertical`'s fixed `thresh=238` left it at **208, completely untouched — the Short had been shipping the grey-wash bug all along**; on a near-clean frame (bg 252) `create_video_kb`'s adaptive version returned early and left a faint box at 252, which the fixed-threshold version did whiten. The shared function is therefore a deliberate **superset of both**: measure the ring, apply the levels gain only when `150 ≤ bg < 250`, then **always** flatten ≥248 with the soft ramp. Verified byte-identical to the old `create_video_kb` output at bg 170/190/208/225/238/245, so the main assembler's proven behaviour is unchanged; dark non-paper art (bg 60) is still left alone; line work stays at 24 and a red stat survives as `[245,36,36]`. Also exposes `measure_bg()` so a batch can be audited BEFORE a 12-minute render. **LESSON: deduplicating two drifted copies is not cosmetic — do it by writing a superset and proving it against both, because each copy usually handles a case the other misses.**

## Shorts

- **Bespoke vertical Short — embed in the pipeline (preferred over the flat auto-cut)**: The auto-cut from create_short.py reads as flat. Instead, make a BESPOKE Short: at Stage 6 generate `short-script-clean.txt` (~100-130 words / ~8-10 scenes: punchy hook from the episode's strongest beat, the single killer insight, a 'tap to watch the full video' CTA) + `short-image-prompts.txt` (same whiteboard brand style but 9:16 VERTICAL portrait) into a `Short/` subfolder in the episode Drive folder. Short TTS + aeneas run in PARALLEL off the short script (independent of images), just like the main pipeline: run_tts.py <short_script_file_id> <Short_folder_id> short-narration.mp3; then aeneas on short-narration.mp3 + short-script-clean.txt -> short-audio-timings.csv (one plain-text line per scene; call task.output_sync_map_file() to write the JSON). Sham generates the vertical images into Short/Images; then assemble a VERTICAL 1080x1920 Short with burned subs (create_video_kb is 16:9 — needs a vertical variant/flag) ending on the tap-to-watch frame, and schedule. Shorts have NO custom thumbnail (YouTube uses a frame). **PARALLELISE (process update, Sham 21 Oct 2026): generate the Short's `short-script-clean.txt` + `short-image-prompts.txt` at Stage 6, and hand the Short's vertical image prompts to Sham in the SAME image-handoff message as the main 112 (so he generates both sets in one Flow session). Then run the Short's TTS + aeneas DURING the main Stage 7 render so nothing idles — by the time the main video is uploaded, the Short only needs Sham's vertical images + assembly.**
- **Shorts — mandatory after every upload**: Every long-form video must have a companion Short. Run `create_short.py` after `upload_youtube.py` for every episode. **Schedule the Short to go live AFTER the main, NOT before (CORRECTED — Sham, 21 Oct 2026). Default: ~2 hours after the main (e.g. main Wed 4pm BST → Short Wed 6pm BST).** The Short's description + go-live comment LINK to the main video, so if the Short publishes before the main, that link is dead for hours — which makes no sense. The main must already be live when the Short drops. (This supersedes the old "day before / Tuesday" rule, which broke the link. The go-live comment auto-post task must therefore fire ~10 min after the SHORT's publish time, which is now the later of the two.) Script auto-picks hook/reveal/closure from `audio_timings_new.csv`; falls back to proportional if no CSV. Duration target is flexible — what matters is that the Short makes sense as a standalone clip. The closure extension loop must cap at `closure_start + closure_target + 5s` — never grow the window dynamically.
- **Short titles = curiosity hook, NOT a stat (Sham, 23 Oct 2026, from EV vs Gold data)**: A Short's title must pose a curiosity gap, never lead with a number/percentage/tax figure. PROVEN: EV Short "The cheapest car to buy is rarely the cheapest to own" hit 282 views in 18h (~15.6/h); Gold Short "The 20% tax that quietly kills silver" got 3 views (stat-led title = dead). Write Short titles like a scroll-stopping question or counterintuitive claim; save the stat for the payoff inside the clip. ALSO strengthen the Short→long handoff: Shorts drive big reach but convert poorly to the long-form (EV: 282 Short views → only 35 long views), so the Short's final-scene CTA AND the pinned "full breakdown 👉" comment must sell the click with a curiosity gap ("which one actually wins, and how do you split your own £20k? Full maths in the main video"), not a flat "tap to watch". Shorts are the growth engine at this sub count — lean into them.
- **Short final "tap to watch" frame — monkey points DOWN, not up (Sham, 24 Oct 2026)**: On a YouTube Short the description + the Related-video link sit at the BOTTOM of the screen, so the final sign-off / "tap to watch the full video" scene must have the monkey (or whoever) pointing DOWNWARDS toward the bottom of the frame (with a downward arrow), guiding the viewer to the link below — NOT pointing up. Bake this into every Short's last image prompt (`00N_short`). The AI-bubble Short shipped with it pointing up (left as-is per Sham); fix from the next Short onward.
- **Shorts MUST have the "Related video" link set in Studio — MANDATORY manual step (Sham, 24 Oct 2026)**: YouTube removed clickable hyperlinks from Shorts; the ONLY on-Short clickable link to the long video is the native "Related video" feature (shows a tappable link below the channel handle). It is STUDIO-ONLY — there is NO API to set it, so upload_youtube.py / the Data API CANNOT do it. Without it, the Short's spoken/on-screen "tap to watch" CTA has no target (this was the EV/Gold/Annuity/ISA Shorts' problem — link only in description + pinned comment). So for EVERY Short, after it's uploaded, Sham must manually: Studio → Content → Shorts → open the Short → "Related video" → select the long-form video → Save (needs Advanced features / phone-verified; target must be public/unlisted; one related video per Short). TREAT THIS LIKE PINNING — it's a manual Studio action Claude can't automate. Claude's jobs: (1) ALWAYS include "⚠️ Set the Related video in Studio (Short → Related video → the long video)" in the go-live comment auto-post task's reminder message to Sham, and (2) remind Sham at every Short upload. The pinned "full breakdown 👉 [url]" comment + description link remain as backups, but the Related video is the primary on-surface link. BACKFILL: EV (G9HIE6Wy2RY), Gold (shuRaMnuEq8), Annuity (DKNmWm24kik), ISA (RGBZtmd7Wz8) Shorts all need the Related video set in Studio.
- **Short background whitening — assembler now flattens the grey wash (Sham, 25 Oct 2026)**: Flash/Pro (and sometimes Flow) render a faint grey/blue background wash instead of pure `#FFFFFF`. After `trim_center` crops + centres onto a pure-white 1080x1920 canvas, that tinted rectangle shows as a visible **grey box with a white border** on some scenes (measured 008/009 at corner RGB ~230, tint ~24; clean scenes ~253). `create_short_vertical.py` now runs `whiten_bg()` inside `trim_center` BEFORE the crop: every near-white pixel (min channel ≥238) is flattened to pure 255 with a soft 14-level ramp so anti-aliased edges don't halo — colour/content untouched. Result = uniform pure-white frame across all scenes (verified at pixel level, not eyeballed). ALSO reinforce the pure-white prompt opener ("pure flat #FFFFFF white background, no tint, gradient, vignette or grey wash") so the model produces clean white at source. The whitening pass is the deterministic safety net regardless of what the model returns.
- **Shorts segment validation**: Before building a Short, always ffprobe the source MP4 duration and cap all segment endpoints to `actual_duration - 0.5s`. If CSV end_seconds > 1.5× video duration, the CSV belongs to a different episode — discard and use proportional timing.
- **Auto-post go-live comments — standing rule for EVERY scheduled video/Short**: The API cannot post a comment on a private/scheduled video (403 forbidden) and cannot PIN at all (Studio-only). So for every episode, after scheduling the upload(s), create a one-shot scheduled task (`create_trigger`, `create_new_session_on_fire`, `run_once_at`) that fires ~10 min AFTER the latest go-live time to auto-post the comments via the YouTube Data API (token.json → youtube_refresh_token → commentThreads.insert). Post the main video's PINNED COMMENT (from `06-seo-metadata.txt`) on the long-form, and a "Full breakdown here 👉 [main video URL]" comment on the Short. Verify channel = Monkey See Money first; retry on 403; send Sham the comment permalinks. Sham pins manually (API can't pin). Do this for ALL comments on every episode — don't wait to be asked.
- **Shorts cropped at the top / dead space — YouTube Shorts SAFE ZONE (Sham, 6 Nov 2026)**: On the live £5-a-day Short, scene-1 character heads were clipped at the TOP while other scenes had a white gap. `create_short_vertical.py`'s `trim_center` fit content to 82% height + centred — which looked fine in the raw file — but the **YouTube Shorts PLAYER crops ~9% off the TOP on tall phones and its own UI (title/channel/buttons/captions) covers the BOTTOM ~20%**. FIX: `trim_center` now fits content into the central safe band (`TOP_SAFE=9%H`, `BOT_SAFE=20%H` → ~71% height) and centres within it, so content never lands in the top crop or the bottom UI. Verified: a full-frame image ends with exactly 9% clear top / 20% clear bottom. Belt-and-braces: keep key Short content in the central ~70% at prompt stage too.

## Upload, SEO & YouTube admin

- **PACKAGING NOW COMES BEFORE THE SCRIPT — Stage 2 (Sham, 16 Dec 2026)**: Sham's call, and the data backs it. The title and thumbnail are decided and approved *before a word of script is written*; `mf-5-seo` therefore runs TWICE — run 1 at Stage 2 (title + thumbnail + `07-thumbnail-prompt.txt`), run 2 at Stage 6 (description, tags, chapters, pinned comment, community post). Rationale: the 22 Nov audit found **retention is a STRENGTH and distribution is the bottleneck**, so the thing that gates distribution should gate the episode; Doctrine 3 makes the title the exact-match search phrase, so locking it first means the script delivers *that* promise instead of being retrofitted; and it is a **kill gate** — a topic with no clickable title/thumbnail is dropped for the price of one conversation instead of 2,000 words, ~120 images and a 12-minute render. **Chapters must stay at Stage 6** because they need the REAL aeneas timings. Precedent: the salary episode already did this ad hoc (Sham asked for title+thumbnail before Stage 4), and the title was then changed *after* the thumbnail was made, leaving the thumbnail repeating the title rather than adding a hook — exactly the failure this ordering prevents. **Honest caveat to restate whenever it comes up: at 15 subs and 6–47 views per long-form, CTR cannot be measured, so this gate is discipline and judgement, not a measurable test.**
- **The 3-playlist category system + multi-playlist membership (16 Dec 2026)**: pulled Wealth Logic's playlists and found the real mechanic — **234 videos hold 919 playlist memberships, roughly FOUR per video**, with 204 of 234 in a "Best Of" catch-all. They are not organising a library, they are multiplying the surfaces each video can be found on. We had ONE playlist, long-forms only, and 27 Shorts in none — against Doctrine 4 saying YouTube cannot classify us as UK finance. Built three: **The Real Math (UK)** `PLWBCBsmk0mFM` (flagship/catch-all, every long-form + comparison Shorts), **Investing, ISAs & Pensions (UK)** `PL1tiFvtxzWKNzL9L4EPrXt4M9ytEmv-KZ` and **Property, Cars & Tax (UK)** `PLM1B23emIJg0`. All 53 videos filed, 92 memberships, nothing orphaned. **The Investing list is the RENAMED old "Investments" playlist, not a new one — the ID is unchanged so every prior reference still resolves.** `upload_youtube.py` now takes `--topic=invest|property` and files a main video in The Real Math plus that topic list. **Found while verifying: a video from an unrelated channel (NearX, `ZUgWMZuauNc`) had been sitting in the main playlist since 27 June** — literally the "random junk" association Doctrine 4 blames; removed on Sham's say-so, along with retiring the now-redundant `Educational` playlist. `build_playlists.py` is kept in the repo: it verifies the channel first, classifies on explicit title substrings not loose keywords, dry-runs by default and skips anything already present. **LESSON: audit what is actually IN a playlist, not just that the playlist exists — and copy a competitor's mechanics (memberships per video), not just their category names.**
- **Channel check + playlist insert AUTOMATED in `upload_youtube.py` (16 Dec 2026)**: both had been "mandatory" standing rules done BY HAND on every episode since October — the kind of step that works until the one time it is forgotten, and a video published to the wrong channel cannot be moved. Now: `verify_channel()` runs straight after `get_youtube_token()` and **before a single byte is uploaded**, calling `GET /youtube/v3/channels?part=snippet&mine=true` and aborting with exit 1 unless the title is exactly `Monkey See Money`; it also aborts when it cannot confirm the identity at all (network error, non-200, no channel on the account) — an unverified channel is a hard stop, never a warning. `add_to_playlist()` then adds the video to Investments and is **idempotent** (it checks `playlistItems?videoId=` first, so a re-run cannot duplicate). Flags added: **`--short`** (skips the playlist per the standing rule AND prints the Studio Related-video reminder) and `--no-playlist`. The closing summary now prints the verified channel and the playlist result, so a `⚠ Playlist: FAILED` is visible rather than silent. Tested live: the check passed on the real token, a simulated wrong channel aborted with exit 1, and re-adding `ELNNdlxXkyY` (already in the playlist) correctly did nothing. **LESSON: a rule that says "the agent must remember to do X" is a bug report against the script — automate it the moment you notice, and update the rule text, or the next session will keep doing it by hand.**
- **SEO file format**: `06-seo-metadata.txt` must use `TITLES` as the section name (not `TITLE VARIANTS`), with `Primary:` on its own line and the title on the next line. The parser (`upload_youtube.py`) looks for `sections.get('TITLES')` and regex `PRIMARY[^\n]*\n([^\n\[]+)`. Wrong format = upload failure.
- **Audio subfolder**: For the S&P 500 war episode, audio is in an `Audio` subfolder as `.wav`, not `narration.mp3` in the root.
- **File location default**: All assets (images, audio, scripts, CSVs, videos) are always in Google Drive. Never assume local. Never search locally first. Always go to Drive.
- **Episode folder naming — must include date**: All episode Drive folders must be named with a date prefix in the format `YYYY-MM-DD — [Episode Title]`, e.g. `2026-06-18 — What Happens When You Invest £500 Per Month (Year By Year)`. If a folder exists without a date, rename it immediately before saving any files.
- **No SRT generation**: YouTube auto-generates captions. `generate_srt.py` was DELETED on 27 Dec 2026 so it cannot be run by mistake, and the `mf-5-seo` SEO.md section that told a session to run it (and to REBUILD it if missing, using banned proportional timing) was replaced at the same time. Set `defaultLanguage` and `defaultAudioLanguage` to `en-GB` on upload — that's all that's needed.
- **Pinned comment**: upload_youtube.py auto-posts the pinned comment after upload. BUT it only works on public/unlisted videos — not private/scheduled. For scheduled videos, post the comment manually in Studio once live, then pin it (3 dots → Pin) within 60 min.
- **Auto-scheduling**: upload_youtube.py automatically schedules publish for next Wednesday at 4pm UK time, minimum 2 days after upload. No `--privacy` flag needed — scheduling is always on.
- **Filename = title slug**: Video and thumbnail filenames must match the video title (slugified). This is SEO best practice. upload_youtube.py handles this automatically.
- **Stagger comment posts ~1/min (anti-spam)**: When posting a batch of competitor comments/replies, space them out (~60s apart, e.g. time.sleep(60) between each in the posting loop) rather than firing them all in one burst — rapid-fire posting across many channels is a spam signal that can get the account flagged. Keep volume low (3-5/week). The Friday draft routine is draft-only (Sham pastes manually), so this applies when Claude posts directly.
- **"Comments disabled" false alarm = viewer-side Restricted Mode**: If comments look missing but the channel default is Comments=On and videos are madeForKids=False, check the video page footer for "Restricted Mode has hidden comments for this video." Restricted Mode is a per-browser/per-network VIEWER setting (often force-enabled on corporate networks like Fujitsu) that hides ALL comments channel-wide — nothing is wrong with the uploads. Fix: turn Restricted Mode off (avatar menu / page footer), or view on a phone/home network. Not an API or Studio channel issue.
- **Comments enabled is a Studio-only setting — NOT controllable via API/upload_youtube.py**: YouTube videos inherit the channel default "Comments on your new videos" (Studio → Settings → Community → Defaults). The YouTube Data API has NO field to read or set comment enable/disable, so upload_youtube.py cannot turn comments on. If comments are off, fix the default in Studio (set to "Allow all comments") and bulk-apply to existing videos (Content → select all → Edit → Comments → Allow all). Made-for-kids is NOT the cause here (channel + videos all madeForKids=False). Verify "comments = Allow all" in Studio as part of the upload checklist.
- **Pre-upload channel check — mandatory**: Before every `upload_youtube.py` run, verify the authenticated channel via `GET /youtube/v3/channels?part=snippet&mine=true`. Confirm it returns "Monkey See Money" before proceeding. If it returns anything else, stop and re-authenticate.
- **Skip-a-Wednesday scheduling**: To target the Wednesday after next, temporarily set `MIN_DAYS_BUFFER = 4` in `upload_youtube.py` before running, then reset to `2` immediately after. With buffer=4, today (Mon) + 4 days = Fri, next Wednesday = the one after next.
- **upload_youtube.py rename bug**: The slug rename must happen AFTER download, not before. File is downloaded directly to the slugged filename path now — do not reintroduce a pre-download rename.
- **Competitor video research**: To find a competitor video ID, use the YouTube Data API search endpoint with a refreshed `youtube_refresh_token`: `GET https://www.googleapis.com/youtube/v3/search?part=snippet&q=QUERY&type=video` with Bearer auth. Then pass the video ID to Gemini for transcript extraction.
- **Pipeline stage order (FIXED — non-negotiable, clean sequential 1–11)**: Stage 1 Trend/topic research → Stage 2 Packaging gate (title + thumbnail, BEFORE the script) → Stage 3 Script (`02-`/`03-`) → Stage 4 Image prompts (`04-image-prompts.txt` + `00b-character-references.txt` if named chars) → Stage 5 TTS (`narration.mp3`) → Stage 6 aeneas timings + SEO + community post draft (`audio_timings_new.csv`, `06-seo-metadata.txt`, `07-thumbnail-prompt.txt`) → Stage 7 video assembly (`create_video_kb.py --subs`) → Stage 8 upload → Stage 9 bespoke Short → Stage 10 wrap-up incl. go-live comment auto-post task (immediately after Short, no gate) → Stage 11 Analytics. **The old 5a/5b split is RETIRED** — timings+SEO is Stage 6 and assembly is Stage 7. Stages 5+6 depend only on the clean script, so they run in parallel with Sham generating images; assembly (Stage 7) runs the moment images land. Community post is drafted at Stage 6 inside `06-seo-metadata.txt` — post manually in Studio on publish day. **Approval gate after every stage except 9→10 — always wait for Sham's sign-off before proceeding.** Never skip a stage. Never run stages out of order.
- **Drive uploads — use Python requests, not MCP tool**: `mcp__99a10a78__create_file` / `update_file` tools frequently hit approval-prompt loops and fail silently. Always upload/update Drive files using `requests` with Drive API v3 directly (Bearer token from `drive_refresh_token`). See the multipart upload pattern in the session learnings above.
- **Playlists — add every main video to the "Investments" playlist (GAP in upload_youtube.py)**: `upload_youtube.py` does NOT add videos to any playlist — this was being missed. After uploading each MAIN video, add it to the channel's **Investments** playlist (id `PL1tiFvtxzWKNzL9L4EPrXt4M9ytEmv-KZ`, the finance playlist) via `playlistItems.insert` (part=snippet, resourceId.videoId). Channel playlists: Investments (13+), Educational (PL1tiFvtxzWKO53p5UfH70HeX33jJKFzAD), Songs, Football. Shorts are NOT added to Investments (keep them out of the long-form playlist unless Sham makes a dedicated Shorts playlist). Do this for every episode at upload; ideally fold it into upload_youtube.py later.
- **Weekly performance review routine (trig_01M7LBCSZNm994FEigiwH3Es)**: fires Mondays 08:52 UK, fresh session, pulls last-~30-day uploads' public stats (views/velocity/likes/comments) via YouTube Data API + RETENTION via the Analytics API, flags standout + laggard (Shorts called out separately), sends Sham a tight summary.
- **YouTube resumable upload robustness (410/401)**: `upload_youtube.py` now (a) recreates the resumable session and restarts from byte 0 on a 404/410 (session invalidated — you cannot resume a dead session), and (b) refreshes the YouTube access token and retries on intermittent 401/403 during both session creation and chunk PUTs. A 410 mid-upload used to leave a broken video (duration `P0D`) plus a crash on `r.json()`; if a broken upload is found, delete it (videos.delete, 204) and re-run — delete may itself 401 transiently, so retry it.
- **NEVER conclude a channel is deleted from one API miss — Wealth Logic false alarm (27 Nov 2026)**: On 18 Nov the YouTube API returned ZERO results for Wealth Logic's channel ID (UCZ-H-n8fa7NqReTRKe7ByEg) AND for a known video of theirs, and a name search only surfaced copycats. I wrongly concluded the channel had been taken down and edited the comment routine to skip it. It was a TRANSIENT API glitch — the channel was live the whole time (101k subs, 215 videos) and had been publishing almost DAILY throughout. RULE: a channel/video lookup returning nothing is a glitch until proven otherwise — retry on a later run, check a second signal (e.g. the public watch page or a different endpoint), and NEVER edit pipeline config to drop a competitor off one failed lookup. **STRATEGIC NOTE: Wealth Logic has pivoted hard US-centric** ("It's a Blessing to live in America", "The ENTIRE American Housing Crisis", "Why Moving to a Cheaper State Is Backfiring on Americans") — they are NOT competing for UK search terms, which widens our UK moat (Doctrine 3). They also still own the "(The Real Math)" tagline and post ~daily; that cadence is their volume play.

## Other

- **KB every-other**: `i > 0 and i % 2 == 1` in the render loop = 50% KB, skipping scene 0 (the opening hook). Never apply KB to the first scene.
- **KB movement file**: Old `05-kb-movements.txt` has verbose descriptions — `movement_to_effect_idx()` should return `None` for unrecognised text and fall back to cycling, not default to pan left to right.
- **Monkey action rule**: Every monkey scene must show the monkey mid-action with a prop (pressing button, holding umbrella, looking through binoculars, etc.). Never just standing. Enforced in VISUAL-RULES.md and SKILL.md.
- **create_short_vertical.py used WRONG episode's images — FIXED (Sham caught it, 23 Oct 2026)**: Two compounding bugs: (1) the segment loop read a HARDCODED filename `{i:03d}_short.jpg`, but Flow exports name files `001_short_<timestamp>.jpg`, so the real images were ignored; (2) the WORK dir `/tmp/.../short_build` was PERSISTENT and never cleared, so it silently used leftover `001_short.jpg..009_short.jpg` from the PREVIOUS episode's Short (EV images landed in the ISA Short with ISA audio). FIX applied: the script now `shutil.rmtree(WORK)` at start AND maps segments to the ACTUAL sorted downloaded filenames (`imgnames[i-1]`). LESSON: ALWAYS ffmpeg-extract 2-3 frames from an assembled Short/video and VIEW them before sending to Sham — never trust "built OK". A clean exit code does not mean the right images were used.

## ⏳ PENDING — Renumber the pipeline stages (raised by Sham, 16 Dec 2026)

**The problem Sham hit, in his words:** *"I'm a bit confused with the stages because stage one, then
you got one B, then two, then three, then four, but then now you're saying stage three is the image
prompt."*

He is right, and it is a real defect rather than a presentation quibble. When packaging was inserted
as **1b** on 16 Dec 2026 the new step was bolted on rather than numbered in, so the ordinal of every
later stage now disagrees with its position in the run:

*(The table below records the OLD broken numbering — do not renumber it, it is the evidence.)*

| Was spoken as | Was actually the | Step | Is now |
|---|---|---|---|
| Stage 1 | 1st | Trend | 1 |
| Stage 1b | 2nd | Packaging gate (title + thumbnail) | 2 |
| Stage 2 | 3rd | Script | 3 |
| Stage 3 | 4th | Image prompts | 4 |
| Stage 4 | 5th | TTS | 5 |
| Stage 5 | 6th | aeneas timings + rest of SEO | 6 |
| Stage 6 | 7th | Assembly | 7 |
| Stage 7 | 8th | Upload | 8 |
| Stage 8 | 9th | Short | 9 |
| Stage 9 | 10th | Wrap-up | 10 |
| Stage 10 | 11th | Analytics | 11 |

**✅ DONE 17 Dec 2026.** Renumbered to a clean sequential 1–11 with packaging as Stage 2, in one
sweep: 207 `Stage N` references across 16 markdown files, plus the stage tables in `PIPELINE.md`
and `mf-pipeline/SKILL.md`, the stage column in `README.md`, the arrow chains in `CLAUDE.md` and
`mf-5-seo`, and the approval-gate exception (was `8→9`, now `9→10`).

**Skill DIRECTORY names were deliberately NOT renamed**, so `/mf-2-script` etc. keep working.
That means the digit in a skill name no longer matches the stage it runs:

| Skill | Runs at stage |
|---|---|
| `mf-1-trends` | 1 |
| `mf-5-seo` | **2 and 6** (runs twice) |
| `mf-2-script` | 3 |
| `mf-3-images` | 4 |
| `mf-4-tts` | 5 |
| `mf-6-video` | 7 |
| `mf-7-upload` | 8 |

**Go by the stage number in the docs, never by the digit in a skill name.** Renaming them to
`mf-trends`, `mf-script`, `mf-images`… (no digits at all) would remove the mismatch permanently
and is the right long-term answer, because `mf-5-seo` spans two stages and so can never carry a
single correct number. Not done — it breaks muscle memory on the slash commands, so ask first.

**Two regex traps hit while doing this sweep, for whoever does the next one:**
1. A pattern like `(Stages?)\s+(\d+)(\s*[–—]\s*)?(\d+)?` will match the em-dash in a heading
   such as `## Stage 1 — Trend Research`, consume it as a range joiner, find no second number,
   and then DROP it — silently producing `## Stage 1Trend Research`. Wrap the joiner and the
   second number in ONE optional group: `(?:(\s*[–—]\s*)(\d+))?`.
2. `Stages 4+5` needs `+` as a joiner or you get `Stages 5+5`.
Both were caught only by diffing the output. Always re-read the headings after a bulk renumber.

**Why it has to be one sweep, not incremental:** a half-renumbered pipeline is worse than the current
state, because a session reading `CLAUDE.md` and a session reading a skill file would disagree about
what Stage 5 is.

**Do it between episodes, never mid-run** — the housing episode (16 Dec 2026) is live and already
part-built under the old numbering.

**Status: NOT STARTED.** Sham paused all work immediately after the Stage 4 image prompts were saved.

## TTS pace-lock has a CEILING but no FLOOR — found 16 Dec 2026

The housing episode's narration came back at **152.6 wpm (13:46 for 2,099 words)**, against the
channel's proven 165–171 wpm band. Sham accepted it, but the cause is a real gap in `run_tts.py`
and it will recur.

**The mechanism.** `pace_lock()` computes `target = min(median, ABSOLUTE_WPM_CEILING)` where the
median is the median of this batch's own chunk paces. That line exists to stop a uniformly FAST
batch shipping fast (the 26 Nov incident: 161–209 wpm, median 188, shipped at 179). It does its job
in that direction. But it is one-sided:

| Batch comes back | median | target used | result |
|---|---|---|---|
| Fast (26 Nov) | 188 | **170** (capped) | protected ✓ |
| Slow (16 Dec) | **157** | **157** (median wins) | fast chunks dragged DOWN to 157 ✗ |

This batch's chunk paces were `[147, 136, 177, 156, 156, 155, 159, 143, 157, 178, 145, 171, 176, 195]`.
Six chunks were slowed to 157; the seven already below it were kept at their natural pace by design
("never speed slow ones up"). So the slow chunks set the median, the median became the ceiling, and
the only chunks that could have pulled the average back toward the band were the ones that got
slowed. A slow batch makes itself slower.

**The fix (NOT applied — needs Sham's say-so, since it changes the "never speed up" design rule):**
clamp the target from both ends, e.g. `target = min(max(median, ABSOLUTE_WPM_FLOOR), ABSOLUTE_WPM_CEILING)`
with a floor around 160, and allow a modest speed-up (cap ~1.12x) when the whole batch is slow.
Pitch-preserving `atempo` is already used in the other direction, so the tooling is there.

**Interim workaround if a slow batch ships again:** a single global `atempo` on the merged file
(152.6 → 168 wpm is 1.101x) takes seconds and costs no TTS quota. Regenerating usually is NOT an
option the same day — the free tier caps at roughly 13 chunks and a full episode uses ~14.

**Always measure `words / (duration/60)` on the merged file and state the number.** The per-chunk
log looks healthy ("natural pace kept") even when the overall result is 12 wpm under target.

---

## ✅ RESOLVED 17 Dec 2026 — the character count is set by FORMAT, not by a single number

Found 16 Dec 2026 when Sham asked why the housing episode has four named characters.
Reconciled on his instruction ("sort out 8") on 17 Dec. **The rule now reads the same in
every file — a single number was never the right answer, because the cap depends on what
the viewer is asked to do:**

| Format | Characters |
|---|---|
| **Comparison — X vs Y** | **2. HARD max.** Never a third rival option. |
| **Ranking — "where do you rank?"** | **up to 4** (waypoints on one scale, not rivals) |
| **Single person's journey** | 1 |
| **Pure explainer / macro** | 0 — monkey only |

Hard ceiling 4 in any episode. Unnamed one-beat figures don't count; named ones do.

**What the contradiction was** (kept as the record of why this wording exists):

| Where | What it said |
|---|---|
| `CLAUDE.md` → Non-Negotiable Operating Rules → Script | "0–4 per episode, never more than 4" |
| `mf-2-script/references/CHARACTERS.md` line 3 | "Two per episode" |
| `mf-2-script/references/CHARACTERS.md` line 53 | "0, 1, 2, or 3 — never more than 3" |
| `mf-2-script/SKILL.md` line 96 | "0 to 3 per episode" |
| `mf-2-script/SKILL.md` line 211 | "0–4 per episode" — the same file contradicting itself |
| `CLAUDE.md` → Doctrine → 2026-11-22 SEO audit | "NEVER do 3-way, 2 characters max" |

Five places, not four — `mf-2-script/SKILL.md` disagreed with itself 115 lines apart, which
is why a reader could obey the skill and still be wrong. **Lesson: when a rule appears in
more than one file, a `grep` for every phrasing of it is part of changing it** — the 14 Dec
lift of the 3-cap edited two files and left four stale.

The doctrine line is the only one backed by evidence: the 3-way Day Trader episode
retained **7.7%**, while the 2-character comparisons hold at 46–61%. It should outrank
the looser rule, and did not — the housing episode was cast to the "never more than 4"
line and shipped with Tom, James, Emma and Aisha.

**Why that episode is not the Day Trader failure mode**, for the record: Day Trader raced
three characters on one axis simultaneously. The housing episode has one protagonist
(Tom, 13 scenes) plus three sequential single-beat illustrations that never share the
screen — James 36–38, Emma 44–52, Aisha 95–103. Each exists because Tom structurally
cannot be them (no second salary, parents without £30,000, and he bought rather than rented).

**The real cost is thin characters, not confusion.** James gets 2 scenes and Aisha 3. A
character on screen for ~15 seconds is a name to remember with no retention payoff; both
could have been unnamed ("a couple on two average salaries") at zero loss.

**When reconciling, the open question for Sham is:** a hard 2 named characters, or 2 named
plus unnamed extras for one-beat illustrations? Note that renaming after TTS is expensive —
spoken names mean re-recording `narration.mp3`, re-running aeneas and editing the affected
prompts, i.e. Stages 5 and 6 again. **Cast the episode at Stage 3, not later.**

---

## Image prompts: name what is ON a chart, or the generator invents filler

Found 17 Dec 2026, housing episode scene 95. The prompt said *"Aisha stands beside a hand-drawn
spreadsheet pinned to the canvas, one finger tracing a column"* — it never said what the
spreadsheet contained. Flow filled it with meaningless Q1/Q2/Q3 columns and numbers
(128, 271, 230, 1,405 …) that have nothing to do with the scene.

The generator rendered the prompt faithfully; the prompt was underspecified. **This is the
inverse of the stat rule.** The stat rule covers numbers the narration speaks. This covers
props that *look* like they hold data — spreadsheets, charts, tables, ledgers, screens,
graphs, receipts, forms. If the prompt names one and does not say what is on it, the model
makes something up.

**Rule: any data-bearing prop must have its contents specified in the prompt** — either the
real figures from the scene, or an explicit instruction that it carries no readable numbers
(e.g. "the columns are drawn as plain squiggles, with no readable numbers").

Shipped as is that time: a 5.7-second frame that reads as "a chart", no £/$/€ breach. Not
worth a re-roll, but worth never repeating.

### Amendment 17 Dec 2026 — the floor-only fix above is NOT the right fix

Reading `pace_lock()` properly shows the missing floor is only half the problem.
`target = min(median, ABSOLUTE_WPM_CEILING)`, and then **every chunk faster than
target is dragged down to exactly target**. With a median of 157 the six good
chunks at 171–195 were all slowed to 157 — a slow median actively pulls good
audio down, it does not merely fail to lift bad audio up.

**Recommended instead (Sham: "leave as is for now", 17 Dec 2026 — do NOT implement
without asking again):**
1. **Band, not a point: 163–172 wpm** — the channel's own proven range (164–171).
   Anything inside the band is untouched; natural chunk-to-chunk variation is a
   feature, and preserving it is what the "never speed up" rule actually protected.
2. **Correct outliers only.** Above 172 → slow to 172. Below 163 → speed to 163.
3. **Allow speed-up, capped at 1.10x.** `atempo` is pitch-preserving and transparent
   to ~1.10x, audibly processed only past ~1.25x. The housing episode needed exactly
   1.10x (152 → 167). A chunk needing more than that is a bad TTS run — regenerate it,
   do not stretch it.
4. **Hard-stop on the MERGED file**: abort if `narration.mp3` lands outside 160–175 wpm.
   This is the real failure — 152.6 wpm shipped silently and was only caught by
   measuring by hand.

Do not raise the band to ~180: the 14 Dec episode shipped at 179 and was judged too
brisk. This content is number-dense (£245,700, £184,100, 5.97%) and figures need air.

---

## A rename does NOT propagate to scheduled tasks — audit them every time

Found 17 Dec 2026, and only because Sham asked whether cleanup was a pipeline step.

A scheduled task stores its prompt as **plain text**. Skill names, file paths and stage
numbers written into that prompt are frozen at creation and do not follow any later rename,
move or renumber. Nothing warns you: the task stays `enabled`, `next_run_at` looks healthy,
and the last run shows `SUCCEEDED` because the previous fire predated the rename.

**What this actually broke.** The 16 Dec skill rename (`monkey-finance-*` → `mf-*`) and the
17 Dec stage renumber left two live tasks pointing at things that no longer exist:

| Task | Fires | Broken reference |
|---|---|---|
| Weekly Pipeline Kickoff `trig_01NmJM7GJgyFiNsh8XonECFb` | Wed 23 Dec | asked for the `monkey-finance-pipeline` skill **twice** — a name that now resolves ONLY to the stale April–May synced copy (6 stages, `state.json`, 25-word scenes) |
| Weekly performance review `trig_01M7LBCSZNm994FEigiwH3Es` | Mon 21 Dec | told itself to edit `seo-thumbnail SEO.md`, `scriptwriter STRUCTURE.md` and `image-prompts` — none are paths any more, so its self-improve step would have found nothing to edit and failed silently |

The failure mode is the nastier kind: the kickoff would not have errored, it would have
**run the old pipeline** and produced work to the wrong rules.

**The rule:** whenever a skill name, a reference path or a stage number changes, run
`list_triggers` in the same session and read every stored prompt. Fix with `update_trigger`
(prompt only — it keeps the task's identity and run history; never delete and recreate, which
loses both). This is now Stage 10 Step 3.

**Also worth knowing:** `git grep` cannot find these. Task prompts live server-side, not in
the repo, so a repo-wide sweep for a renamed string reports clean while the tasks stay broken.
Nothing in the working tree will ever flag this for you.

---

## The weekly performance review has never actually run — gitignored token.json in a fresh container

Found 17 Dec 2026 when Sham asked whether a scheduled performance review existed.

`trig_01M7LBCSZNm994FEigiwH3Es` ("Monkey See Money — weekly performance review", Mondays
08:52 Europe/London) was created **21 Oct 2026** and has fired every week since. Evidence it
has never completed:

- **Zero commits** matching its own instructed message format (`git log --all --grep="Weekly SEO self-improve"` → empty).
- The **Weekly SEO Learnings Log holds two entries** (26 Oct baseline, 22 Nov audit), both
  written by interactive sessions. The routine is instructed to append one EVERY week.
- Its last run took **24 seconds** (14 Dec, 08:52:37 → 08:53:01) — against 111s for the
  Wednesday kickoff and 251s for the comments routine. It cannot pull six analytics endpoints,
  edit files, commit and push in 24 seconds.
- `last_run.status` still reads **SUCCEEDED**, because the session ended without raising an
  error to the scheduler. **A "SUCCEEDED" scheduled run proves only that the session started
  and exited — never that it did the work.** Check the duration and the side effects.

**Root cause:** `token.json` is gitignored, and these routines fire with
`create_new_session_on_fire` into a FRESH container holding only the git checkout. So the file
is absent, step one fails, and the session exits in seconds. The comments routine
(`trig_01CfXW5rP3ZuVEhEnFrvfacj`) hit exactly this and was patched on **27 Nov** with a Drive
restore step — **the fix was applied to that one routine only** and never generalised, which is
the same single-file-fix failure as the character-count rule.

**The restore path:** `_secrets` folder `1A7wrN7I866WHDYqRd5oHmQPIsrBgr3gj` holds
`token.json.backup` (id `11bUFxTsVOex1Te6GQGWyiNrHW5BaLPa2`). It is 570B vs the live file's
1134B, but that is NOT staleness — it carries every durable credential and omits only
`access_token` and `youtube_access_token`, which are regenerated from the refresh tokens.

**⚠️ The blocker Sham must clear:** restoring needs the **Google Drive connector attached to
the routine**, and the review has `mcp_connections: []`. `update_trigger` cannot attach
connectors — only `create_trigger` takes a `connectors` parameter, and recreating would lose the
run history. **Connectors must be added in the claude.ai routines UI.** The prompt now attempts
the restore and, failing that, messages Sham instead of dying quietly.

**Rules this sets:**
- **Any routine that reads `token.json` needs the Drive restore step AND the Drive connector.**
  Audit all of them when one is found broken, not just the one in front of you.
- **Every routine must end in either a committed artefact or an explicit failure message.**
  Silence is a failed run.
- **Judge a routine by its side effects, never by `last_run.status`.** For this one the test is
  a new dated bullet in the Learnings Log and a matching commit.

---

## A scheduled task must hand off through the REPO — Drive is not a handoff

Found 23 Dec 2026 when Sham asked what stage we were on and was told "Stage 1, pick a topic",
hours after he had already approved a topic.

**What happened.** The Wednesday kickoff (`trig_01NmJM7GJgyFiNsh8XonECFb`) fired at 07:52,
researched the trend, created the episode folder
`2026-12-23 — Solar Panels UK vs No Solar — Who's Richer After 10 Years`
(`1VupaCjR5PstfVx5YJbej3Mu8anzIG8XY`), wrote `01-trend-report.md` and
`07-thumbnail-prompt.txt`, pushed Sham a notification, and he approved the topic. Then its
session ended. The next session — the one Sham was typing in — had **no idea the episode
existed**, because the kickoff made **no commit and wrote no `EPISODES.md` entry**. `git log`
for the day showed one commit, and it was not the kickoff's.

**Sham's own diagnosis was that the task had run in claude.ai rather than Claude Code.** It had
not: it followed rules that exist only in `CLAUDE.md` (v4 packed-white thumbnail template,
£-only, "never spoil the verdict", Wealth Logic as source) and wrote to Drive with the project's
credentials, neither of which a plain chat can do. He was right that there was a handoff break;
the mechanism was session isolation, not the product.

**Root cause:** every task here is `persist_session: false`, so each run is a fresh session that
dies at the end. Drive files are invisible to a later session unless something points at them,
and nothing did.

**The rule:** any scheduled task that starts or advances an episode MUST, as its last step,
write an `EPISODES.md` entry (folder id, every file id, stage reached, what is outstanding,
every risk and unverified figure) and `git add -A && git commit && git push`. A run that ends
without a pushed entry is a FAILED run however good the work was. **`EPISODES.md` is the
handoff file: if it is not there, it did not happen.**

**Do NOT fix this by binding tasks to a long-lived session.** A persistent session re-sends its
whole history every turn, which `CLAUDE.md` already names as the single largest token cost in
this project. Fresh sessions plus a repo handoff is the right shape.

**Second fault in the same run:** the kickoff was told to stop at Stage 1 and wrote
`07-thumbnail-prompt.txt` anyway — a Stage 2 artefact — whose headline "WHO WASTED £10,000?"
rests on a cost the report itself lists as unverified. The prompt now hard-stops at Stage 1 and
requires any title or thumbnail figure to be verified at a primary source or labelled unverified
to Sham.

---

## EPISODES.md is not authoritative for what is already published — check the channel

Found 23 Dec 2026. Sham asked "do I have a video similar to that already? Worth checking" after
Buy To Let vs Index Funds was recommended to him as a fresh Wealth Logic adaptation. He was
right to ask.

**Property vs Stocks — The Real Math was already public**: `Q8jgqdQKTe8`, 20 May 2026, built
from the same Wealth Logic source (Real Estate vs Stocks), with the finished 55 MB MP4,
narration, timings, 00-source-transcript-wealth-logic-original.txt and thumbnail still sitting
in Drive folder `14wJDYLxkPX2_ltbwxv8VS8b2kk4orMVq`. Characters Jake and Marcus, which predate
the fixed roster.

**Why the check missed it.** The Stage 1 prompt says to check `EPISODES.md` so an
already-published topic is not proposed. But that row read:
`| Property vs Stocks — The Real Math | 14wJDYLxkPX2_ltbwxv8VS8b2kk4orMVq |` — folder id only,
no YouTube id, no status, like every row written before IDs were recorded. A published episode
is indistinguishable there from an abandoned folder. The authoritative source is the channel's
own uploads playlist, paged through `playlistItems`.

**Fixed:** backfilled the real YouTube ids onto nine early rows from the upload list, and made
the channel check binding in `CLAUDE.md` before any topic is proposed.

**The more valuable finding underneath it.** The long-form has **12 views**. Its own Short on
the identical topic, `Qp_CvYDJamg`, has **2,106** — the biggest video on the channel, the one
the doctrine cites as our best reach. 175×, same subject, same week. So the topic was never the
problem; the packaging was. The long-form title, "Property vs Stocks — The Real Math", contains
no term anyone searches.

**Rule: where a topic is already published and under-performing, the move is a RETITLE, not a
rebuild.** The assets exist and the audience signal is already there. Rebuilding spends an
episode to reach the same place.

### Comparison phrases have no search volume — the topic noun does

Measured 23 Dec 2026 while validating three candidate topics, GB-scoped (vidIQ):

| Phrase | Est. monthly | In-country GB |
|---|---|---|
| `sipp vs isa` + 9 variants | **<750** each | — |
| `buy to let vs index funds` | **<750** | — |
| `are solar panels worth it uk` | **<750** | — |
| `premium bonds` *(every specific variant <750)* | 28,054 | 5,611 |
| `stocks and shares isa` | 47,968 | **27,981 · GB 58%** |
| `buy to let` | 53,062 | **21,849 · GB 44%** |
| `plug in solar` | 81,780 | **32,128 · GB 38%** |

`sipp` itself is under 750 and down 75%. Nobody types the comparison; they type the thing.
Doctrine 3's instinct is right — the title should be the exact phrase people search — but the
phrase we have been choosing is the comparison, which has no volume. **Lead with the
high-volume topic noun and put the comparison after it.** This is a plausible contributor to
Search being only 19% of traffic while retention is a strength.

---

## The mascot drifted because our own prompt told it to restyle him

Found 24 Dec 2026. Sham: *"you are not using the monkey character as the template it looks
different in each image!!!"* He was right, and the cause was ours, not the model's.

**The anchor was never the problem.** `--anchors Monkey.webp` was being passed and the file loads
fine. The canonical reference is a **soft, hand-painted whiteboard illustration**: rounded head,
soft mid-brown fur, broad pale tan muzzle and brow ridge, small low-set rounded ears, dark almond
eyes, a gentle closed smile, a **muted sage-green** suit with green tie and a single gold 'M',
brown shoes and a slim tail.

**What overrode it:** the v4 thumbnail template opened with *"A YouTube thumbnail in bold 2D
cartoon poster style"* and described Monkey as *"drawn large in clean bold black line art"*. Those
are instructions to **re-draw him in a different style**, and a text instruction beats a loosely
held reference image every time. `MONKEY_LINE` pinned only the suit COLOUR, so everything else —
muzzle, brows, ears, fur tone, line weight, saturation — was free to drift on every roll. Three
thumbnails, three different mascots.

**Fix, three parts:**
1. `MONKEY_LINE` rewritten to describe the canonical FACE and BUILD, to require the reference's
   soft shaded rendering rather than flat vector art, and to state that **only pose and expression
   may change**.
2. The styling words were removed from the part of the template that describes *Monkey*. Styling
   language now applies to the type and the background furniture only.
3. `PROMPTS.md` carries the rule with the reason, so nobody re-adds "bold cartoon poster style" to
   his description.

**Second fault, same session:** Sham also asked that nothing overlap the text. The first rolls had
terraced rooftops running up behind the title and Monkey's head crossing the red box. Fixed with a
TEXT CLEARANCE rule in `LIGHT_LINE` plus an explicit band split in the prompt — type in the top
35%, all artwork strictly below it.

**General lesson: when a reference image and the prompt text disagree, the text wins.** If a
generated character keeps drifting, do not blame the anchor or add more anchors — read the prompt
for words that are quietly asking for a different style.

---

## Thumbnails: take Wealth Logic's COMPOSITION, never their art style

Settled 24 Dec 2026 after getting it wrong mid-session.

Sham asked for the Wealth Logic solar thumbnail (311k) replicated with Monkey in their host's
place. Four attempts:

| # | What it was | Verdict |
|---|---|---|
| 1 | White, two houses (SOLAR / NO SOLAR), labelled band, £7,600 price tag | Good, but a comparison — theirs is one house |
| 2 | Their exact 3-line text, one house, calendar, meter with `?`, Union Jack | Close; flag queried |
| 3 | **Same, flag removed** | ✅ **APPROVED** — "whatever you did here was correct" |
| 4 | Flat vector, blue sky, clouds, grass, text beside Monkey | ❌ Rejected |

**The mistake worth remembering.** Between 3 and 4 Sham said the thumbnails looked nothing like
Wealth Logic. I diagnosed two causes in `gen_images_api.py` — the forced pure-white background and
the reserved type band — and loosened both. I also concluded there was an unavoidable fork: their
flat-vector house style versus our soft-painted Monkey reference, and that we would have to
sacrifice one. **All of that was wrong.** Attempt 4 implemented it and he rejected it immediately;
attempt 3, which has white, a reserved band, and the soft mascot, was the one he wanted.

What he actually wants is **our Monkey, rendered to our reference, placed in their composition**:
their three-line text block, their host position and pose, their labelled props, their one-house
subject. Copying their *rendering* is precisely what makes the mascot look like a different
character in every image — the thing he complains about most.

**Two process lessons.**
1. When the brief is "make it look like X", the thing to copy is layout, pose and props — not line
   weight, palette or shading. Rendering is where brand identity lives.
2. I changed shared template rules on my own reading of one complaint, and the change was wrong and
   had to be reverted within the hour. A complaint about one image is evidence about that image.
   Generate a corrected candidate and let him pick FIRST; only edit the template once a specific
   output has been approved. Both loosenings are reverted and the settled state is commented in
   `LIGHT_LINE` so it is not "improved" again.

---

## The mascot drifted because our WRITTEN description of him was wrong

Fixed 24 Dec 2026, after two earlier attempts that only reworded the prompt and did not work.
Sham, escalating: *"you really need to lock in the Mascot!!!!! it looks different all the time!"*

**The anchor was never missing.** `--anchors Monkey.webp` passed the real reference on every single
generation. Two things were actually wrong, and both are in our control:

**1. The text described a different animal.** `MONKEY_LINE` said *"small rounded ears set low on the
sides of the head"*. A 3x bust crop of the reference shows the opposite: **large round ears that
stick out wide**. It also never mentioned two defining features — the **pointed brown quiff** on top
and the **pale tan heart-shaped mask covering brow and muzzle in one continuous area**, framed by
brown fur. The model resolved those gaps differently on every roll. **These models treat a reference
image as a suggestion and the prompt text as instructions: where the two disagree, the text wins.**

**2. The reference face was too small to copy.** `Monkey.webp` is a full-body standing pose on a
1376x768 canvas, so the head is only ~190px and the face perhaps 120px. There was not enough detail
to reproduce.

**The fix, both halves together:**
- `Monkey-bust.png` added to Character References (`1ObdWnyzOsU6pOCvbd-I_bdDjShcC-yps`) — the head,
  shoulders and gold 'M' cropped from the reference and upscaled 3x. **Pass it FIRST for thumbnails:
  `--anchors Monkey-bust.png,Monkey.webp`.**
- `MONKEY_LINE` corrected to match the artwork: large wide ears, the quiff, the heart-shaped mask,
  small close-set eyes, small head on broad shoulders, lighter green lapel piping, mint shirt.

**Lesson for any recurring character:** before blaming the generator, crop the reference large and
read your own written description against it, feature by feature. Ours had been wrong for weeks and
no amount of rewording the *rest* of the prompt could have fixed it.

Note `--anchors` is COMMA-separated (`a.png,b.webp`), not space-separated.

## The mascot's eyes were the missing half of the identity (24 Dec 2026)

Three sessions were spent trying to stop the monkey drifting between images. Correcting the written
description (ears, quiff, face mask) helped but did not fix it. The actual remaining cause was that
**the reference had small dark oval eyes, which carry almost no identity** — any two renders of "small
dark eyes" look like different animals, because there is nothing distinctive to copy.

Sham supplied a 157x140 crop of the look he wanted: **large white eyes with dark pupils and catchlights,
open happy grin.** That one change did more for consistency than every wording fix before it.

**What worked, in order:**
1. Update `MONKEY_LINE` FIRST. It still said "small dark oval eyes", and it would have fought any new
   anchor — the text beats the reference image when they disagree.
2. Upscale the supplied crop 5x (LANCZOS) and upload it as `Monkey-eyes-ref.png`.
3. Generate the new anchor with TWO anchors: the eyes reference for the face, `Monkey.webp` for the
   costume and build.
4. **Flash could not do it — Pro could, first time.** Two Flash attempts produced eyes that were too
   small, and the second was worse than the first. Pro (`gemini-3-pro-image`, 11p) matched the reference
   immediately. **For the ANCHOR image specifically, always use Pro** — every other image inherits it,
   so it is the one frame where 11p vs 3p is irrelevant.
5. Crop the bust 3x from the Pro render, upload both as `Monkey-bust.png` / `Monkey.png`, and make
   them the `--anchors` default.

## Expression words in a scene prompt override the mascot's face (24 Dec 2026)

A Flash sample came back with the monkey **scowling** in one frame and **snarling with bared teeth** in
another. The anchor was fine. The cause was wording in our own prompts: *"expression businesslike"* drew
a scowl and *"expression strained"* drew bared teeth. 40 such words were in the 128-prompt file.

Two fixes, and the second is the one that generalises:
- Swapped ~34 effort/tension adjectives for calm equivalents in the prompts file.
- **Added an EXPRESSION RANGE hard limit to `MONKEY_LINE`** so it applies to every episode: effort,
  worry and surprise are shown with the EYEBROWS and HANDS only, never by turning the mouth into a
  grimace. Also made the gold 'M' badge explicitly required (it was being dropped at random).

Note a limit found while testing: where the ACTION implies effort (hauling a rope), the face still
furrows even with a calm adjective. That is acceptable — it is a frown, not a snarl.

## "£ only" made the model write £32.69p (24 Dec 2026)

`MONEY_LINE` said *"show money only in UK pounds using the £ symbol"*, so a per-unit price of `32.69p`
rendered as **`£32.69p`**, which is nonsense. Any episode quoting a unit price hits this — energy, fuel,
mobile data. `MONEY_LINE` now states that a trailing `p` means pence and must never also take a `£`,
and that money figures are copied exactly as the scene states them. Verified on two scenes.

**Cleanup (24 Dec 2026).** Before trashing the old anchors, the repo was grepped for live references —
`mf-5-seo/references/PROMPTS.md` named `Monkey.webp` in three places (the thumbnail command, the Flow
attach step and the checklist) and `gen_images_api.py`'s docstring named `Monkey-mascot.webp`. All were
repointed at the v2 pair first; deleting first would have left the thumbnail workflow pointing at a file
that no longer existed. `Monkey.webp`, `Monkey-bust.png` and `Monkey-eyes-ref.png` are now in Drive trash
(recoverable to ~23 Jan 2027). References in `EPISODES.md` were deliberately left alone — they are the
historical record of what each past episode was actually built with.

### Unlabelled anchors collapse every named character into one person (24 Dec 2026)

A five-scene spot check caught two bugs that had been invisible while every episode's images were
made in Flow (where Sham attaches references by hand and names them).

**1. Anchors were passed as bare image parts.** Fine with one anchor — with `Monkey.png` alone the model
cannot misattribute it. With `Monkey.png,Tom.webp,Emma.jpg,James.webp` attached and no labels, the model
has no mapping from image to name, so it invented all three humans: Tom and Emma did not match their
references, and in a later scene **James was drawn as the same man the model had used for Tom**. Each
anchor now gets a text part naming it immediately before the image. After the fix James and Tom are
plainly different people in the same batch. **Any episode with named characters generated on the API
before this date has mismatched humans** — worth knowing if one is ever re-rendered.

**2. The model invents numbers that are not in the prompt.** Scene 1 asked for no text at all and came
back captioned "Estimated savings: £7,600 / year" — £7,600 is the SYSTEM COST, so the invented caption
was factually wrong on canvas. Scene 44 asked for four labelled icons and no figures, and the model
added a "12-13p" disc carried over from a different scene. `NO_INVENT_LINE` now tells it to draw only
the words and numbers the scene asks for. After the fix both invented items were gone from scene 1 and
the 12-13p disc from scene 44. **It is a reduction, not a cure** — scene 44 still put £7,600 on the
meter. Check any frame whose number a viewer could act on.

**What a reference image actually buys you (measured 24 Dec 2026).** The five reference files were
downloaded and compared side by side against the renders, rather than assumed. Findings:

- A reference image is a **strong influence, not a lock**. It is never ignored, but single garments
  drift between rolls.
- **Monkey is the reliable one because he is described in WORDS as well** (`MONKEY_LINE`). The humans
  had only a picture, which is why they drifted. `CHAR_LOOKS` now gives each of the five a written
  description, read off their own artwork, injected beside their anchor.
- Measured before/after on the same two scenes: Tom lost his teal overshirt with the label alone and
  **got it back once the description was added**; James matched his reference exactly on both rolls
  after labelling. Emma still came back in a coral blazer instead of navy while her hair, skirt and
  boots were right — so expect roughly one wrong garment colour in a handful of character frames.
- **Correction to an earlier claim in this session:** the first unlabelled sample was described as Tom
  and Emma not matching their references. That was wrong — checked against the files, both matched;
  only James was wrong, drawn in Tom's clothes. The bug was narrower than first reported.

**Check character coverage against the NARRATION, not the prompts file (26 Dec 2026).** Sham asked why
the later solar scenes were Monkey-only. The structural answer was fine — the Wealth Logic blueprint
puts the household at the start, the mechanism in the middle and the neighbour late — but checking it
exposed a real defect. Five scenes **name Tom or Emma in the narration and had no character in the
image prompt**: 16, 20, 93, 99 and 121. That breaks the standing rule that a named character must
appear in a scene that names them. The Stage 4 check had compared prompts against prompts, which
cannot catch this. **Add to the Stage 4 quality pass: grep the CLEAN SCRIPT for every roster name and
assert each hit has that character in the matching prompt.** 93, 99 and 121 were still unbuilt and were
fixed free; 16 and 20 were already generated.

**A prompt that names a document but not its contents invites invented US figures (26 Dec 2026).**
Solar scene 85 asked for "a hand-drawn payback calculation on a sheet with a missing line circled" and
named no numbers at all. Flow filled the table itself and defaulted to **US dollars** — `-$100,000`,
`+$30,000`, `+$35,000`, `+$40,000` — figures with no relation to a £7,600 UK system. The £-only rule
in the header did not save it, because the header is guidance and the scene text is the instruction.
**Rule: whenever a prompt shows a form, table, invoice, bill, statement or calculation, write out every
line it should contain and add "add no other row or number".** The API route is partly protected by
`NO_INVENT_LINE`, but Flow sees only the prompt, so the protection has to live in the prompt text.

### An apostrophe in the episode title kills the Drive upload after a 25-minute render (26 Dec 2026)

`create_video_kb.py` built the full solar episode — 128 scenes, Ken Burns, karaoke subtitles,
all of it — and then died with `400 Bad Request` on the very last step. Cause: Drive query
strings are single-quoted, and `drive_delete_existing()` interpolated the filename raw. The
folder is `2026-12-23 — Solar Panels UK vs No Solar — Who's Richer After 10 Years`, so the
apostrophe in "Who's" closed the quote and malformed the query. **The render itself was fine
and `video_kb.mp4` was sitting on disk** — nothing had to be re-rendered, only re-uploaded.
Fixed by escaping backslashes then quotes before building `q`. **Check any other script that
interpolates a name into a Drive `q=` the same way**, and remember the local output survives a
failed upload — never re-run a long render before looking for the file on disk.

### `gemini-2.5-flash` was retired mid-project — pin the ALIAS, not a version (27 Dec 2026)
The transcript step for the retirement episode failed with **HTTP 404: "This model
models/gemini-2.5-flash is no longer available to new users."** The key was fine; the model had
simply been withdrawn, and `models.list` still *lists* it, so a listing check would not have caught
this. Fixed by switching every reference to **`gemini-flash-latest`**, an alias Google repoints at
the current Flash — so the next retirement cannot break us the same way. Transcript then came back
first try, 2,879 words. **Rule: in any Gemini call, prefer `gemini-flash-latest` / `gemini-pro-latest`
over a pinned version number.** The image generator is the exception: it names `gemini-3-pro-image`
deliberately, because thumbnail quality is version-sensitive and a silent model change there would
alter the house style.

## `parse_seo_metadata()` title regex — `PRIMARY` must be on its own line (30 Dec 2026)
`upload_youtube.py:392` uses `re.search(r'PRIMARY[^\n]*\n([^\n\[]+)', ...)`. `PRIMARY[^\n]*`
swallows the whole line, so the capture group takes the line BELOW it. Writing
`PRIMARY: How The Rich Use Debt — 6 Ways (UK)` on one line therefore parsed the title as
`ALT A: How The Rich Use Debt To Get Richer (UK)` — the video would have gone live under the
wrong title with a clean exit code. The shipped format is:

```
PRIMARY (LOCKED at Stage 2, <date>):
<the title on its own line>
```

**Always import `parse_seo_metadata` and assert the parsed title equals the locked title before
uploading `06-seo-metadata.txt`.** A format that merely looks right is not a format that parses.

## Image drift that a count check cannot see — and stray $ signs (30 Dec 2026, debt episode)
- **Symptom:** 131 prompts = 131 scenes = 131 images, every gate green, yet images 62-121 each showed the line
  before. Cause: one beat had two prompts (62), another had none (122); the 132 count was "fixed" by trimming a
  prompt to hit the number, and the wrong one went.
- **Caught by:** reading narration and prompt side by side. A 3-frame check of the video MISSED it (all three
  sampled frames sat outside the drifted band).
- **Now enforced:** `check_prompt_alignment.py` (Stage 4, hard-fails on numbered-item anchors - it fails the drifted
  file at exactly 81/95/108) and `review_image_sheets.py` (post-Flow, every image captioned with its own line).
- **Dollar signs:** 18 images across the episode. A "£ only" header does not bind Flow, and it adds decorative
  coins/notes to scenes that never mention money. tesseract found 1 of 10 - OCR is useless on marker glyphs.
  Fix: literal quoted £ text, the sterling closer on EVERY prompt, and "Nothing else on the canvas: no coins,
  no banknotes, no money bags and no currency symbols" where money is not the subject.

## create_video_kb.py: lost end hold, ignored flags, temp litter (30 Dec 2026)
- **Ending cut off:** the audio mux used `-shortest`, so the video was trimmed to the narration and the
  5s LAST_SCENE_BONUS hold on the final scene was silently dropped - on every episode, despite the log
  printing "Last scene extended by 5s". Fixed: `-af apad -t <sum of durations>`, plus a length gate that
  aborts before upload if the file is shorter than narration + hold. Tested: 3s audio, 8s video.
- **`--crossfade` did nothing:** unknown flags were silently ignored, so every episode shipped with hard
  cuts. Unknown flags now abort. Crossfade in the full render is not implemented - an open decision.
- **Temp litter:** segments were written next to the output in the repo folder (262 files). Now a
  private temp dir, removed after the mux.

## Keyword demand without vidIQ — `check_demand.py` (30 Dec 2026)
- vidIQ ran out (3 credits, keyword tool costs 5) mid-Stage 1. Google Trends and YouTube autocomplete were both proxy-blocked.
- Fix: `suggestqueries.google.com` and `trends.google.com` added to the `maxm cloud` environment allowlist (Sham approved).
- **Autocomplete works and is the backup.** It returns real typed phrases in popularity order; a phrase that shows up under several seeds is the exact-match title (`uk government bonds explained` appeared under both "uk government bonds" and "uk bonds").
- **Google Trends returns 429 every time** to scripted calls from this server, even after a 45s pause. Not worth more effort; use the Trends website by hand if a relative-volume graph is truly needed.
- Autocomplete gives ORDER, not volume. Pair it with the Data API top-video views (built into the script) for the size signal.

## Gemini TTS can silently SKIP words — pace-lock then hides it (30 Dec 2026)
- Gilts episode, chunk 7: 162 words came back as audio for ~95 words (309 wpm raw). `pace_lock` slowed it 0.75x to "170 wpm", so the merged file looked in-band while words were missing.
- Fix in `run_tts.py`: `TRUNCATION_WPM = 230`. A freshly generated chunk above it raises and is retried; a resumed chunk above it aborts the merge with instructions (delete locally AND in Drive `tts_chunks/`).
- Lesson: an in-band FINAL wpm proves nothing. Read the per-chunk RAW wpm line every run; anything far above ~200 is lost text, not fast speech.

## A character's NAME in a prompt is not the character IN the picture (30 Dec 2026)
- Gilts scene 48 narration names Tom; the prompt said "with Tom's loan document between them". A grep for "Tom" passed it, Flow drew no Tom, and the image review caught it only on a second look.
- Rule: in a scene that names a character, the character must be the grammatical SUBJECT of a clause ("Tom holding…", "Tom looks…"), never only a possessive. Check that, not the bare name.

## Lessons from 31 Dec 2026 (car, investing and benefits episodes)
- **Retention, not the thumbnail, was the main leak.** Studio screenshots: Salary and Rent vs Buy both lost 55-60% of viewers in the first ~60s; on Salary the cliff sat exactly on the "you will find out…" agenda section. Rule now in CLAUDE.md (first 60 seconds).
- **Stage 11 had never run once** (defined as "7 days after publish", when the session had already ended). Now the last step of every episode via `review_analytics.py`. The Monday weekly task also fired for ~5 weeks with no commits; **cause still not diagnosed**.
- **Verify before stating facts about competitors.** I told Sham Wealth Logic had "a human presenter" and "years of uploads"; both wrong (AI cartoon channel, first video Jan 2026). Pull the data first, then speak.
- **Verify announced policy before scripting.** The "Cash ISA cut to £12,000 from April 2027" had been scrapped in the Oct 2026 Budget; caught by a web search before TTS.
- **Gemini monthly spend cap blocks TTS, transcripts AND thumbnails at once.** Backups: vidIQ `vidiq_video_transcript` for transcripts (5 credits); Flow for thumbnails. Raise the cap at aistudio.google.com/spend.
- **Vague prompt words get misread by Flow.** "A phone review screen" came back as a phone product advert; an unstated amount came back as £250. Name the exact on-screen text in quotes.
- **On-image text errors are fixed locally in PIL, not re-generated** (scenes 154/155, thumbnail figure, car badge). Free and exact.
- **Thumbnail figures must match the script** (£1,064,820 placeholder vs the script's £1,146,941).
- **Save every prompt to Drive by default**, not only in the chat (Sham, 31 Dec).
- **Search the title as well as the thumbnail text** when looking for a source video: Wealth Logic's "Better off on welfare?" was titled "Are You Loosing For Going To Work In America?".
- **Two bearded brown-haired men (Tom and James) get swapped by Flow** (benefits episode, 31 Dec): Tom was drawn in James's grey hoodie in 7 scenes and James in Tom's teal shirt in 6, including a high-five that read as Tom with Aisha. Naming them is not enough. **When Tom and James share an episode, write each man's clothing into every prompt that shows him** — Tom: open teal shirt over a navy T-shirt; James: grey hoodie — or avoid pairing them.

## Lessons from 1 Jan 2027 (millionaires episode, image fixes)
- **Flow invents data on any chart that has more slots than the prompt filled.** Asked for one labelled slice or bar, it drew 4–6 more with made-up numbers (pie slices, age bars, ladder rungs). Prompts for charts must say exactly how many bars/slices/rungs to draw and "no other numbers or labels anywhere".
- **Removing an invented number is not a fix if it leaves the chart empty.** Scene 93 was blanked and Sham caught it: an empty chart reads as broken. When a wrong figure comes off, draw the REAL figure back on in PIL (or re-run), never leave a blank.
- **Show Sham a before/after sheet of every local fix BEFORE rendering** (he asked for it on 1 Jan). Build it with PIL: one row per scene, original left, fixed right, one line saying what changed.
- **Whiting out near an axis can erase the axis.** Re-check each fix image by eye at full size after editing.
- **Subtitles now burn in via ASS/libass (1 Jan 2027, Sham approved after a side-by-side test).** `create_video_kb.py --subs` writes `subs.ass` (two layers per word event: green opaque box for the active word, white outlined phrase on top) and burns it in one ffmpeg encode. Saves ~3-4 min per render. libass size 40 matches the old PIL 36px; box corners are square (libass cannot round them). Old path kept behind `--pil-subs`.
- **Check the Monkey's LIMBS on every generated thumbnail (1 Jan 2027).** London v2 had three arms (two holding boxes plus one on his chin) and I passed it; Sham caught it. When a prompt gives him a prop AND a gesture, say which hand does which and add "exactly TWO arms". Sham now wants the thumbnail TEXT to make in Flow himself rather than API generations.
