#!/usr/bin/env python3
"""Shared image preparation for the Monkey Finance assemblers.

Both create_video_kb.py (16:9 main) and create_short_vertical.py (9:16 Short)
need the same background whitening, and for six weeks they each carried their
own copy of it. They drifted:

  * create_short_vertical.whiten_bg(thresh=238)  — fixed threshold. Flattens any
    pixel already at 238+. A deeper wash (the salary episode measured 208) is
    left completely untouched, because no pixel clears the threshold.
  * create_video_kb.whiten_bg_adaptive()         — measures the real background
    from the border ring and applies a levels gain to lift it to 255 first.

Only the main assembler was ever fixed, so the Short kept shipping the grey-wash
bug it was supposedly fixed for in Oct 2026. This module is the single
implementation both now import, and it is deliberately a superset of both:

  1. measure the background from the border ring
  2. if it is a washed white-paper image, apply the levels gain (the adaptive fix)
  3. ALWAYS flatten what is left near-white to pure #FFFFFF, with a soft ramp

Step 3 is what the fixed-threshold version did, and it is kept unconditionally so
that switching the Short to the adaptive path cannot regress the narrow case of a
background sitting at 250-254 — that is above the adaptive gain's cut-off but
still not pure white, and insetting it onto a pure-white canvas shows a faint box.

Do not re-add a local copy of this to either assembler.
"""

RING_PX      = 3      # border ring sampled to measure the background
GAIN_MAX_BG  = 250.0  # at or above this the paper is clean enough to need no gain
GAIN_MIN_BG  = 150.0  # below this it is not white-paper art — leave it alone
FLAT_AT      = 248.0  # at or above this, force pure white
RAMP_FROM    = 234.0  # soft ramp start, so anti-aliased edges do not halo


def whiten_bg_adaptive(im):
    """Flatten a grey/blue background wash to pure #FFFFFF.

    Takes and returns a PIL RGB Image. Content keeps its detail — a gain of ~1.13
    leaves dark line work dark; only the paper goes white. A non-RGB image, or one
    whose background is too dark to be white paper, is returned untouched.
    """
    import numpy as np
    from PIL import Image as _Img

    a = np.asarray(im).astype('float32')
    if a.ndim != 3:
        return im

    mn = a.min(axis=2)
    r = RING_PX
    ring = np.concatenate([mn[:r, :].ravel(), mn[-r:, :].ravel(),
                           mn[:, :r].ravel(), mn[:, -r:].ravel()])
    bg = float(np.median(ring))

    if bg < GAIN_MIN_BG:
        return im                      # not white-paper art — do not touch it

    out = a.copy()
    if bg < GAIN_MAX_BG:               # washed — lift the measured background to 255
        out = np.clip(a * (255.0 / bg), 0, 255)

    # Always flatten the near-white remainder, whether or not a gain was applied.
    mn2 = out.min(axis=2)
    out[mn2 >= FLAT_AT] = 255.0
    band = (mn2 >= RAMP_FROM) & (mn2 < FLAT_AT)
    if band.any():
        f = ((mn2[band] - RAMP_FROM) / (FLAT_AT - RAMP_FROM))[:, None]
        out[band] = out[band] * (1 - f) + 255.0 * f

    return _Img.fromarray(np.clip(out, 0, 255).astype('uint8'))


def measure_bg(im):
    """Return the measured border-ring background level (255 = pure white).

    Exposed for the pre-render grey-wash check, so a batch can be audited before
    a 12-minute render rather than after it.
    """
    import numpy as np
    a = np.asarray(im).astype('float32')
    if a.ndim != 3:
        return 255.0
    mn = a.min(axis=2)
    r = RING_PX
    ring = np.concatenate([mn[:r, :].ravel(), mn[-r:, :].ravel(),
                           mn[:, :r].ravel(), mn[:, -r:].ravel()])
    return float(np.median(ring))
