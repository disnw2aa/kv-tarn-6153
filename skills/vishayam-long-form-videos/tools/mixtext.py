"""On-screen words: TEXT=mix (Tamil + English) or TEXT=english (default, as always). Used by infographic.py, story2d_render.py and whiteboard.py."""
import os, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
MODE = os.environ.get('TEXT', 'english'); MIX = MODE == 'mix'
if MODE not in ('mix', 'english'): raise SystemExit('TEXT is mix or english')
TAMIL = re.compile('[\u0b80-\u0bff]')
SPOKEN = re.compile('லோன்|பெட்ரோல்|பேங்க்|சேலரி|ப்ராஃபிட்|லாஸ்|டேக்ஸ்|(?<![\u0b80-\u0bff])பில்(?![\u0b80-\u0bff])|இஎம்ஐ|கம்பெனி|பட்ஜெட்')      # English words must stay in English letters


def css(): return f'@font-face{{font-family:Ta;src:url("{(ROOT / "engine/tamil.ttf").as_uri()}");unicode-range:U+0B80-0BFF}}' if MIX else ''


def js(): return (ROOT / 'kit2d/mix.js').read_text(encoding='utf-8') + '\n' if MIX else ''


def mark(folder): (pathlib.Path(folder) / 'text.txt').write_text(MODE)      # plan.py info warns when a clip has the other language


def ready(): return "Promise.all([document.fonts.load('50px An'),document.fonts.load('50px Ta','அ')])" if MIX else "document.fonts.load('50px An')"


def check(text, what):
    """Tamil only with TEXT=mix; no English word spelled in Tamil letters"""
    if TAMIL.search(text) and not MIX: raise SystemExit(f'PROBLEM: {what} has Tamil words: put TEXT=mix in front (he chose the Tamil + English mix), or write it in English')
    m = SPOKEN.search(text)
    if m: raise SystemExit(f"PROBLEM: {what}: '{m[0]}' is an English word in Tamil letters: write it in English letters")
