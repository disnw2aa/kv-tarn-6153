#!/usr/bin/env python3
"""Check YouTube titles before sending them:  python tools/title_check.py "title 1" "title 2" "title 3"
FIX = must be corrected; LOOK = read it again and decide. Ends with code 1 when something must be fixed."""
import re, sys
MAX, LEFT = 95, 50          # YouTube allows 100; phones cut the title after about 50
ORDER = re.compile(r"(உடனே|இப்பவே)\s*(வாங்கு|போடு)|வாங்குங்க|வாங்கிடுங்க|வாங்காதீங்க|வாங்கவே\s*வாங்காதீங்க|"
                   r"\b(buy|invest|skip|sell|avoid)\s*(பண்ணுங்க|பண்ணாதீங்க|பண்ணிடுங்க)|"
                   r"\b(don'?t|do not|never)\s+(buy|invest|sell)\b|\b(buy|sell|invest)\s+(this|it|now|in)\b", re.I)
BLAME = re.compile(r"\b(scam|scams|scammer|fraud|frauds|cheat|cheating|cheater)\b|மோசடி|ஏமாத்து|ஸ்கேம்|திருட்டு", re.I)
size = lambda s: len(s.encode('utf-16-le')) // 2      # an emoji counts as 2, the safe way


def check(t):
    fix, look = [], []
    n, parts = size(t), [p.strip() for p in t.split('|')]
    if n > MAX: fix.append(f'{n} characters, the limit is {MAX}')
    if len(parts) > 2: fix.append('more than one |')
    if not all(parts): fix.append('one side of | is empty')
    if re.search('[<>]', t): fix.append('YouTube does not accept < or >')
    if not (re.search('[஀-௿]', parts[0]) and re.search('[A-Za-z]', parts[0])): fix.append('the first part is not a Tamil + English mix')
    if len(parts) == 2:
        if size(parts[0]) > LEFT: fix.append(f'left side has {size(parts[0])} characters, the limit is {LEFT}')
        if re.search('[஀-௿]', parts[1]): fix.append('right side must be English only')
    if ORDER.search(t): fix.append(f'order to the viewer: "{ORDER.search(t).group(0)}"')
    if BLAME.search(t): look.append(f'"{BLAME.search(t).group(0)}": not allowed if a company, brand or person is named')
    if n < 60: look.append(f'only {n} characters: is there a second reason to click?')
    return n, fix, look


if __name__ == '__main__':
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    bad = 0; pipes = 0
    for t in sys.argv[1:]:
        n, fix, look = check(t); bad += bool(fix); pipes += '|' in t
        print(f"{'FIX ' if fix else 'OK  '} {n:3d}  {t}")
        for x in fix: print('        FIX:', x)
        for x in look: print('        LOOK:', x)
    if len(sys.argv) == 4 and pipes != 2: print(f'LOOK: {pipes} of 3 titles have |; the rule is 2 with and 1 without')
    sys.exit(bool(bad))
