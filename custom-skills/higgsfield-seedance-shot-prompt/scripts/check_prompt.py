#!/usr/bin/env python3
"""Checks a finished Seedance 2.5 video prompt written in the higgsfield-seedance-shot-prompt form.

It only reads the prompt and reports. It never writes or rewrites text.

usage:  python3 check_prompt.py prompt.txt [--duration 30] [--json]

ERROR (E_*) must be fixed. NOTE (N_*) is worth a look: fix it unless it is intended.
Exit code: 0 no errors, 1 at least one error, 2 bad arguments.
Python 3 standard library only."""
import argparse
import json
import math
import re
import sys

BLOCKS = ['SCENE CONTEXT', 'STYLE', 'LIGHTING', 'SPATIAL LAYOUT', 'SHOT STRUCTURE',
          'SHOT', 'SOUND', 'POSITIVE CONSTRAINTS']
MAX_SECONDS = 30
MIN_SECONDS = 4
MAX_CHARS = 60000

TAG = r'@[A-Za-z0-9_][A-Za-z0-9_\-]*'
NUM = r'\d+(?:\.\d+)?'
SHOT_HEAD = re.compile(r'^SHOT\s+(\d+)\s*\(\s*(%s)\s*s?\s*[–-]\s*(%s)\s*s?\s*\)\s*$' % (NUM, NUM))
BEAT = re.compile(r'^\s*(%s)\s*(?:[–-]\s*(%s))?\s*s\b\s*[—–:-]' % (NUM, NUM), re.M)
QUOTE = re.compile(r'"([^"\n]+)"|“([^”\n]+)”')

REST = r'\b(holds?|settles?|stands? still|eases?|creeps?|crawls?|glides?|slowly|gently|barely)\b'
GEAR = r'\b(tripod|gimbal|steadicam|dolly track|dolly|slider|crane|rails|camera rig|on a rig)\b'
SHAKE = r'\b(shaky|jittery|documentary[- ]style)\b'
FREEZE = r'\b(freezes?|frozen|holds? the pose|holds? still|stands? motionless)\b'
CENTRE = (r'\b(centered|centred|symmetrical|one-point perspective|square to the lens|'
          r'in the middle of the frame|in the centre of the frame|in the center of the frame|almost into the lens)\b')
NEG = r'\b(no|never|nobody|no one|not a|not an|without)\s+([a-z][a-z\-]+)'
NEG_OK = {'music', 'cuts', 'cut', 'subtitles', 'captions', 'text', 'pause', 'gap', 'gaps', 'break',
          'longer', 'more', 'less', 'matter', 'one', 'other', 'doubt', 'end', 'sooner', 'slowing',
          'stopping', 'braking', 'warning', 'hesitation', 'delay'}
MUSIC = r'\b(music|soundtrack|melody|song|bassline|kick drum)\b'
STYLE_OF = r'\b(in the style of|inspired by|as in the (?:film|movie|series|game)|like the scene (?:in|from)|homage to)\b'
COUNT_WORDS = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8,
               'nine': 9, 'ten': 10, 'eleven': 11, 'twelve': 12}


def num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def unquoted(text):
    """The text with spoken lines blanked out: a line is verbatim and may be in any language."""
    return QUOTE.sub(lambda m: '"' + ' ' * (len(m.group(0)) - 2) + '"', text)


def sentences(text):
    return [x for x in re.split(r'(?<=[.!?])\s+|\n+', text) if x.strip()]


def split_blocks(text):
    """Returns ([(label, body, line_no)], [(unknown all-caps header, line_no)])."""
    out, unknown, cur, buf, start = [], [], None, [], 0
    for i, line in enumerate(text.split('\n'), 1):
        s = line.strip()
        lab = s if (s in BLOCKS and s != 'SHOT') else None
        if lab is None and SHOT_HEAD.match(s):
            lab = 'SHOT'
        elif lab is None and re.match(r'^SHOT\b', s) and not s.startswith('SHOT STRUCTURE') and len(s) < 60:
            lab = 'SHOT?'
        elif lab is None and re.fullmatch(r'[A-Z][A-Z /&\-]{4,}', s):
            unknown.append((s, i))
            lab = 'OTHER:' + s
        if lab:
            if cur:
                out.append((cur, '\n'.join(buf), start))
            cur, buf, start = lab, ([line] if lab in ('SHOT', 'SHOT?') else []), i
        else:
            buf.append(line)
    if cur:
        out.append((cur, '\n'.join(buf), start))
    return out, unknown


def stated_totals(body):
    """(seconds, shot count) as the text states them, or None for each."""
    sec = re.search(r'\b(%s)\s*s\b(?!\s*[—–-])' % NUM, body)
    cnt = re.search(r'\b(\d+|%s)\s+shots?\b' % '|'.join(COUNT_WORDS), body, re.I)
    n = None
    if cnt:
        w = cnt.group(1).lower()
        n = COUNT_WORDS.get(w) if w in COUNT_WORDS else int(w)
    elif re.search(r'\b(single|one) continuous (take|shot)\b', body, re.I):
        n = 1
    return (num(sec.group(1)) if sec else None), n


def check(text, duration=None):
    found = []
    err = lambda code, msg: found.append(('ERROR', code, msg))
    note = lambda code, msg: found.append(('NOTE', code, msg))

    if duration is not None and (num(duration) is None or duration <= 0):
        err('E_ARG_DURATION', 'duration must be a positive number of seconds, got %r' % duration)
        duration = None

    blocks, unknown = split_blocks(text)
    labels = [b[0] for b in blocks]
    get = lambda name: '\n'.join(b for l, b, _ in blocks if l == name)

    for s, i in unknown:
        if s.startswith('NEGATIVE'):
            err('E_NEGATIVE_BLOCK', 'line %d: a "%s" block; write the wanted state inside the blocks instead of a list of bans' % (i, s))
        elif 'STYLE' in labels and labels.index('OTHER:' + s) > labels.index('STYLE'):
            note('N_UNKNOWN_BLOCK', 'line %d: "%s" is not a block of this form (%s); a block for a special reference goes before STYLE' % (i, s, ' / '.join(BLOCKS)))
        else:
            note('N_EXTRA_BLOCK', 'line %d: extra block "%s"; fine if it explains one special reference (a music or video reference), with one idea in it' % (i, s))
    for lab, body, i in blocks:
        if lab == 'SHOT?':
            err('E_SHOT_HEADER', 'line %d: shot header not readable: "%s"; write it as SHOT n (a–b s) alone on its line' % (i, body.split('\n')[0].strip()))
    known = [l for l in labels if l in BLOCKS]
    for r in BLOCKS:
        if r not in known and not (r == 'SHOT' and 'SHOT?' in labels):
            err('E_BLOCK_MISSING', 'block %s is missing' % (r if r != 'SHOT' else 'SHOT 1'))
    for r in sorted(set(known)):
        if r != 'SHOT' and known.count(r) > 1:
            err('E_BLOCK_DUP', 'block %s appears %d times' % (r, known.count(r)))
    order = [BLOCKS.index(l) for l in known]
    if order != sorted(order):
        err('E_BLOCK_ORDER', 'blocks out of order: %s; the order is %s' % (' > '.join(dict.fromkeys(known)), ' > '.join(BLOCKS)))

    shots = []
    for lab, body, i in blocks:
        if lab != 'SHOT':
            continue
        m = SHOT_HEAD.match(body.split('\n')[0].strip())
        shots.append((int(m.group(1)), num(m.group(2)), num(m.group(3)), body))
    clip_end = None
    if shots:
        nums = [s[0] for s in shots]
        if nums != list(range(1, len(nums) + 1)):
            err('E_SHOT_NUMBER', 'shot numbers are not 1..n in order: %s' % nums)
        if shots[0][1] != 0:
            err('E_SHOT_START', 'SHOT 1 does not start at 0 s')
        for n_, a_, b_, _ in shots:
            if a_ is None or b_ is None or b_ <= a_:
                err('E_SHOT_RANGE', 'SHOT %d has an empty or reversed time range' % n_)
        for (n1, a1, b1, _), (n2, a2, b2, _) in zip(shots, shots[1:]):
            if b1 is not None and a2 is not None and abs(b1 - a2) > 1e-6:
                err('E_SHOT_GAP', 'gap or overlap between SHOT %d (ends %g s) and SHOT %d (starts %g s)' % (n1, b1, n2, a2))
        clip_end = shots[-1][2]
        if clip_end is not None:
            if duration and abs(clip_end - duration) > 1e-6:
                err('E_SHOT_DURATION', 'the last shot ends at %g s, but the clip is %g s' % (clip_end, duration))
            if clip_end > MAX_SECONDS + 1e-6:
                err('E_CLIP_TOO_LONG', 'the shots add up to %g s; one Seedance 2.5 generation is at most %d s' % (clip_end, MAX_SECONDS))
            elif clip_end < MIN_SECONDS - 1e-6:
                note('N_CLIP_SHORT', 'the shots add up to %g s; a generation is %d to %d s' % (clip_end, MIN_SECONDS, MAX_SECONDS))
        for name in ('SHOT STRUCTURE', 'SCENE CONTEXT'):
            sec, cnt = stated_totals(unquoted(get(name)))
            if name == 'SHOT STRUCTURE' and sec is None and name in known:
                note('N_NO_LENGTH', 'SHOT STRUCTURE does not state the length in seconds')
            if sec is not None and clip_end is not None and abs(sec - clip_end) > 1e-6:
                err('E_LENGTH_MISMATCH', '%s says %g s, but the shots add up to %g s' % (name, sec, clip_end))
            if cnt is not None and cnt != len(shots):
                err('E_SHOT_COUNT', '%s says %d shot(s), but there are %d SHOT blocks' % (name, cnt, len(shots)))
        st = get('SHOT STRUCTURE')
        cuts = re.search(r'\bcuts?\s+(?:only\s+)?at\s+((?:%s\s*s?\s*(?:,|and|,\s*and)?\s*)+)' % NUM, st)
        real = [s[1] for s in shots[1:]]
        if cuts:
            said = [num(x) for x in re.findall(NUM, cuts.group(1))]
            if said != real:
                err('E_CUTS_MISMATCH', 'SHOT STRUCTURE gives cuts at %s, the SHOT headers give %s' % (said, real))
        elif real and 'SHOT STRUCTURE' in known:
            note('N_NO_CUTS', 'SHOT STRUCTURE does not list the cut times (the SHOT headers give %s)' % real)
        if len(shots) == 1 and 'SHOT STRUCTURE' in known and not re.search(r'no cuts|continuous take|continuous shot|one take', st, re.I):
            note('N_SINGLE_TAKE', 'one shot: say so in SHOT STRUCTURE ("Single continuous take, no cuts, real time"), or the model may cut on its own')
        if len(shots) > 1 and clip_end and shots[-1][1] is not None and clip_end - shots[-1][1] > 5 + 1e-6:
            note('N_LAST_SHOT', 'the last shot runs %g s; it works best at 5 s or less, medium or close, with an action in it' % (clip_end - shots[-1][1]))

    for n_, a_, b_, body in shots:
        if a_ is None or b_ is None:
            continue
        rows = body.split('\n')[1:]
        cams = [r for r in rows if re.match(r'^\s*CAMERA\b', r)]
        if len(cams) == 0:
            err('E_CAMERA_MISSING', 'SHOT %d has no CAMERA line' % n_)
        elif len(cams) > 1:
            err('E_CAMERA_MANY', 'SHOT %d has %d CAMERA lines; a shot has one camera instruction. A second setup is a new shot' % (n_, len(cams)))
        inshot = [r for r in rows if re.match(r'^\s*In this shot\b', r, re.I)]
        if not inshot:
            note('N_SHOT_PARTS', 'SHOT %d has no "In this shot:" line (who is in frame, where, what is in whose hands)' % n_)
        elif not re.search(TAG, inshot[0]):
            note('N_SHOT_TAGS', 'SHOT %d: the "In this shot:" line has no @tag; a character named without a tag drifts' % n_)
        if not re.search(r'^\s*Light:', body, re.M):
            note('N_SHOT_PARTS', 'SHOT %d has no "Light:" line' % n_)
        if b_ - a_ >= 7 and cams and not re.search(r'locked frame|four edges fixed', cams[0], re.I) \
                and not re.search(r'\b%s\s*s\b' % NUM, cams[0]):
            note('N_LONG_SHOT', 'SHOT %d runs %g s and its CAMERA line has no time in it; a shot of 7 s or more needs a camera move with timed checkpoints, or an intended locked frame' % (n_, b_ - a_))

        beats = [(num(m.group(1)), num(m.group(2)) if m.group(2) else None, m.start()) for m in BEAT.finditer(body)]
        for ln in rows:
            if re.match(r'^\s*[-−]?\s*\d[\d.–-]*\s*s\b\s*[—–:-]', ln) and not BEAT.match(ln):
                err('E_BEAT_FORMAT', 'SHOT %d: a timed beat is not readable: "%s"; write "X.X–Y.Ys — ..." or "X.Xs — ..."' % (n_, ln.strip()[:50]))
        if not beats:
            note('N_NO_BEATS', 'SHOT %d has no timed beats ("X.X–Y.Ys — one event")' % n_)
        elif len(beats) > 2 * (b_ - a_) + 1e-6:
            note('N_DENSITY', 'SHOT %d: %d beats in %g s; keep to one or two events per second' % (n_, len(beats), b_ - a_))
        prev = None
        for i, (t0, t1, pos) in enumerate(beats):
            if t0 is None:
                continue
            if t0 < a_ - 1e-6 or t0 > b_ + 1e-6:
                err('E_BEAT_OUTSIDE', 'SHOT %d (%g–%g s): a beat at %g s is outside the shot' % (n_, a_, b_, t0))
            if t1 is not None and t1 <= t0:
                err('E_BEAT_RANGE', 'SHOT %d: beat %g–%g s has an empty or reversed range' % (n_, t0, t1))
            elif t1 is not None and t1 > b_ + 1e-6:
                err('E_BEAT_OUTSIDE', 'SHOT %d (%g–%g s): beat %g–%g s runs past the end of the shot' % (n_, a_, b_, t0, t1))
            if prev is not None and t0 < prev - 1e-6:
                err('E_BEAT_ORDER', 'SHOT %d: the beat at %g s comes after a beat at %g s' % (n_, t0, prev))
            prev = t0
            seg = body[pos:beats[i + 1][2]] if i + 1 < len(beats) else body[pos:]
            seg = seg.split('\nLight:')[0]
            later = [bt[0] for bt in beats[i + 1:] if bt[0] is not None and bt[0] > t0 + 1e-6]
            end = t1 if t1 is not None else (later[0] if later else b_)
            for q in [x or y for x, y in QUOTE.findall(seg)]:
                words = len(re.findall(r"[\w']+", q))
                if words == 0:
                    continue
                win = (end or 0) - t0
                if win < 0.1:
                    err('E_LINE_WINDOW', 'the line "%s" has no time to be spoken (window %g s)' % (q, win))
                    continue
                if words < 3:
                    continue
                rate = words / win
                if rate > 3.5:
                    err('E_LINE_RATE', 'the line "%s": %d words in %.1f s (%.1f words a second); plain speech is about 2.5. Widen the window or cut the line' % (q, words, win, rate))
                elif rate > 2.8:
                    note('N_LINE_FAST', 'the line "%s": %.1f words a second, fast' % (q, rate))

    if 'SPATIAL LAYOUT' in known and not re.search(r'^\s*First frame\s*:', get('SPATIAL LAYOUT'), re.I | re.M):
        err('E_NO_FIRST_FRAME', 'SPATIAL LAYOUT has no "First frame:" line (everyone in place and already in action)')
    style = get('STYLE')
    if 'STYLE' in known and not re.search(r'\bno music\b', style, re.I) and not re.search(r'the only music is', style, re.I):
        err('E_STYLE_MUSIC', 'STYLE has no music sentence; write "No music, no music effects, only SFX." (or "The only music is @audio ..." with an audio reference), or the model adds background music')
    pc = [x for x in get('POSITIVE CONSTRAINTS').split('\n') if x.strip()]
    if len(pc) > 3:
        note('N_CONSTRAINTS_LONG', 'POSITIVE CONSTRAINTS has %d lines; keep 2–3 that repeat facts in the same words' % len(pc))

    bad_space = []
    for m in re.finditer(TAG, text):
        a, b = m.start(), m.end()
        if (a > 0 and not text[a - 1].isspace() and text[a - 1] not in '(["“') or (b < len(text) and not text[b].isspace()):
            bad_space.append(text[max(0, a - 12):b + 6].replace('\n', ' '))
    if bad_space:
        err('E_TAG_SPACING', 'a tag needs a space on both sides (%d place(s)), e.g. "...%s..."' % (len(bad_space), bad_space[0]))
    tags = {}
    for t in re.findall(TAG, text):
        tags.setdefault(t.lower(), set()).add(t)
    for low, forms in sorted(tags.items()):
        if len(forms) > 1:
            err('E_TAG_CASE', 'one tag is written in different ways: %s' % ', '.join(sorted(forms)))
    shot_text = '\n'.join(s[3] for s in shots)
    for low, forms in sorted(tags.items()):
        t = sorted(forms)[0]
        if shots and not re.search(re.escape(t) + r'(?![\w\-])', shot_text, re.I):
            note('N_TAG_NOT_IN_SHOTS', 'tag %s is never used inside a SHOT; a thing shows up in the frame where its tag is written' % t)

    body = unquoted(text)
    sents = sentences(body)
    cam = [x for x in sents if re.search(r'\b(CAMERA|[Cc]amera|[Tt]he frame)\b', x)]
    hits = sorted({m.group(1).lower() for x in cam for m in re.finditer(REST, x)})
    if hits:
        note('N_REST', 'camera sentences use words of rest (%s): they pull the camera toward a still, mounted look; if stillness is intended write "locked frame"' % ', '.join(hits))
    g = sorted({m.group(1).lower() for m in re.finditer(GEAR, body, re.I)})
    if g:
        note('N_GEAR', 'camera equipment is named (%s): named gear can be drawn in the frame; describe what the frame does' % ', '.join(g))
    s_ = sorted({m.group(1).lower() for m in re.finditer(SHAKE, body, re.I)})
    if s_:
        note('N_SHAKE', '"%s": this switches on a shake filter; describe the body that moves the frame (a step, a breath, a blow)' % ', '.join(s_))
    fz = sorted({m.group(1).lower() for m in re.finditer(FREEZE, body, re.I)})
    if fz:
        note('N_FREEZE', '"%s": this gives a still picture; write the pause as life (she looks, breathes, nods)' % ', '.join(fz))
    c = sorted({m.group(1).lower() for m in re.finditer(CENTRE, body, re.I)})
    if c:
        note('N_CENTRE', 'centre magnets (%s): they pull a frontal, centred frame' % ', '.join(c))
    for x in sents:
        for m in re.finditer(r'toward(?:s)? the (left|right)(?: edge)? of the frame[^.;]*?\b(left|right) shoulder (?:is )?(?:nearest|closest)', x, re.I):
            if m.group(1).lower() != m.group(2).lower():
                err('E_GEOM_34', 'a three-quarter turn contradicts itself: turned toward the %s of the frame needs the %s shoulder nearest the lens: "...%s..."' % (m.group(1).lower(), m.group(1).upper(), x.strip()[:110]))
        cs = re.search(r"\b(?:behind|over|past)\s+(?:her|his|their|@\S+\s*'s)\s+(left|right)\s+shoulder", x, re.I)
        ns = re.search(r'\b(left|right)\s+shoulder\s+(?:is\s+)?(?:nearest|closest)', x, re.I)
        if cs and ns and cs.start() < ns.start() and cs.group(1).lower() != ns.group(1).lower():
            err('E_GEOM_SIDE', 'the camera is behind the %s shoulder but the %s shoulder is nearest the lens: "...%s..."' % (cs.group(1).lower(), ns.group(1).lower(), x.strip()[:110]))
    if re.search(r'\bsomersault', body, re.I):
        note('N_WORD', '"somersault": write the direction and the order of the phases instead')
    if re.search(r'\bas if\b', body, re.I):
        note('N_WORD', '"as if": a comparison; the model may draw the second thing')
    if re.search(r'\b(ramps?|gradually)\b', body, re.I):
        note('N_WORD', '"ramp / gradually": change speed with a cut, or with one sentence such as "snaps to real speed at X s"')
    if re.search(r'\b\d+\s?mm\b', body):
        note('N_MM', 'millimetres in the prompt: give the view in degrees and say what the frame shows')
    if re.search(r'\bf/\d|\bISO\s?\d', body):
        note('N_LENS_DATA', 'f-stops or ISO in the prompt: describe what is seen instead (what is sharp, what is soft, how dark)')
    so = sorted({m.group(1).lower() for m in re.finditer(STYLE_OF, body, re.I)})
    if so:
        note('N_STYLE_OF', '"%s": a pointer at someone else\'s work says nothing the model can film; describe the technique in plain words' % ', '.join(so))
    negs = [body[max(0, m.start() - 15):m.end() + 15].replace('\n', ' ') for m in re.finditer(NEG, body, re.I)
            if m.group(2).lower() not in NEG_OK]
    if negs:
        note('N_NEG', 'negations that may name what they ban (what is named gets drawn), %d: %s' % (len(negs), ' | '.join('...%s...' % x for x in negs[:4])))
    has_music_block = any(l.startswith('OTHER:') and 'MUSIC' in l for l in labels)
    if not has_music_block:
        stray = []
        for lab, b_, i in blocks:
            if lab == 'STYLE':
                continue
            if re.search(MUSIC, unquoted(b_), re.I):
                stray.append(lab if lab != 'SHOT' else b_.split('\n')[0].strip())
        if stray:
            note('N_MUSIC', 'music words outside STYLE (%s): without an audio reference, music is not written into the prompt; write the rhythm of bodies and things' % ', '.join(stray))

    left = re.findall(r'\[[^\]\n]*\]', text)
    if left:
        err('E_BRACKETS', 'square brackets are left in the text (%d), e.g. %s: the form is not filled in' % (len(left), left[0][:40]))
    if re.search(r'[Ѐ-ӿ一-鿿぀-ヿ]', body):
        err('E_SCRIPT', 'non-English script outside quoted lines; the prompt text is English (a spoken line may be in any language)')
    n = len(text)
    if n > MAX_CHARS:
        err('E_LENGTH', '%d characters: a prompt over %d is refused' % (n, MAX_CHARS))
    elif n > 20000:
        note('N_LENGTH', '%d characters: over 20,000 a prompt tends to fall apart; cut duplicates first' % n)
    elif n > 14000:
        note('N_LENGTH', '%d characters: the usual range is 3,000–7,000, up to about 14,000 with many shots; cut duplicates first' % n)
    return found, len(shots), n


def main(argv=None):
    ap = argparse.ArgumentParser(description='Check a Seedance 2.5 video prompt (higgsfield-seedance-shot-prompt form).')
    ap.add_argument('prompt', help='path to the prompt text file')
    ap.add_argument('--duration', type=float, help='length of the clip in seconds; the last shot must end there')
    ap.add_argument('--json', action='store_true', help='print the findings as JSON')
    a = ap.parse_args(argv)
    try:
        with open(a.prompt, encoding='utf-8') as fh:
            text = fh.read()
    except OSError as e:
        print('cannot read %s: %s' % (a.prompt, e))
        return 2
    found, n_shots, n_chars = check(text, a.duration)
    errs = [x for x in found if x[0] == 'ERROR']
    if a.json:
        print(json.dumps({'errors': len(errs), 'notes': len(found) - len(errs), 'shots': n_shots, 'characters': n_chars,
                          'findings': [{'level': l, 'code': c, 'message': m} for l, c, m in found]}, ensure_ascii=False, indent=1))
    else:
        print('=== %d errors, %d notes, %d shots, %d characters ===' % (len(errs), len(found) - len(errs), n_shots, n_chars))
        for lvl, code, msg in found:
            print('%s %s: %s' % (lvl, code, msg))
        if not found:
            print('OK: nothing to fix.')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
