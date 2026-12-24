"""Turn the user's AI hook clip (mp4, any size) into frames the clip3d painter plays: python tools/prep_hook_clip.py hook.mp4 engine/clips/hook [seconds=10]
Output: 1068x588 jpg frames at 24 fps (0000.jpg ...). The clip's own audio is ignored (the voiceover stays)."""
import sys, os, subprocess
src, out = sys.argv[1], sys.argv[2]; secs = sys.argv[3] if len(sys.argv) > 3 else '10'
os.makedirs(out, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-t', secs, '-an', '-vf', 'fps=24,scale=1068:588:force_original_aspect_ratio=increase,crop=1068:588', '-q:v', '3', f'{out}/%04d.jpg'], check=True)
print(len(os.listdir(out)), 'frames in', out)
