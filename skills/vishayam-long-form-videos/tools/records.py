#!/usr/bin/env python3
"""Two small lists on GitHub (folder records/). WRITE ONLY WHEN THE USER ASKS; never by yourself, and never change a rule of the skill because of them.
   python tools/records.py videos                               show the video list
   python tools/records.py video "NAME" views=12000 ctr=5.1     add a video or fill in more of its row
   python tools/records.py mistakes                             show the mistakes to avoid (read before each video)
   python tools/records.py mistake "what went wrong" "what to check next time"
Video columns: date topic length opening title thumbnail presenter scenes music views ctr watch_time viewers_left notes.
Only small facts: no video files, scripts, earnings or personal details (the repo is public)."""
import csv, datetime, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import github_repo as gh
V = ['video', 'date', 'topic', 'length', 'opening', 'title', 'thumbnail', 'presenter', 'scenes', 'music', 'views', 'ctr', 'watch_time', 'viewers_left', 'notes']
M = ['date', 'mistake', 'check_next_time']


def load(name, cols):
    p = os.path.join(gh.get(), 'records', name)
    return p, (list(csv.DictReader(open(p, encoding='utf-8', newline=''))) if os.path.exists(p) else [])


def save(p, cols, rows, msg):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n'); w.writeheader(); w.writerows(rows)
    print('uploaded to GitHub' if gh.push(['records'], msg) else 'nothing new to upload')


def main(a):
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30))).strftime('%d-%m-%Y')
    if a == ['videos'] or a == ['mistakes']:
        rows = load(*(('video-list.csv', V) if a[0] == 'videos' else ('mistakes.csv', M)))[1]
        print('\n'.join(' | '.join(f'{k}: {v}' for k, v in r.items() if v) for r in rows) or 'the list is empty')
    elif len(a) == 3 and a[0] == 'mistake':
        p, rows = load('mistakes.csv', M); rows.append(dict(zip(M, (today, a[1], a[2])))); save(p, M, rows, 'Add a mistake to avoid')
    elif len(a) >= 3 and a[0] == 'video':
        new = dict(x.split('=', 1) for x in a[2:]); bad = set(new) - set(V[1:])
        if bad: raise SystemExit(f'unknown columns {", ".join(sorted(bad))}; use {" ".join(V[1:])}')
        p, rows = load('video-list.csv', V); row = next((r for r in rows if r['video'].lower() == a[1].lower()), None)
        if row is None: row = dict.fromkeys(V, ''); row.update(video=a[1], date=today); rows.append(row)
        row.update(new); save(p, V, rows, 'Update the video list')
    else: raise SystemExit(__doc__)


if __name__ == '__main__': main(sys.argv[1:])
