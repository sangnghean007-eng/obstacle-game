# python3 sound.py <times.json> <out.wav>     build.sh runs this. The film is cut to the voice, so the sound is story.py and needs no scene times.
import sys, os, subprocess
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'story.py'), sys.argv[2]], check=True, stdout=subprocess.DEVNULL)
