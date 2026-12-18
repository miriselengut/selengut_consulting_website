import re, io, base64, subprocess, shutil
from PIL import Image
d = '/home/user/selengut-previews'
shutil.copy('/tmp/claude-0/s/352274427194/scratchpad/index-v5-template.html', f'{d}/index.html')
subprocess.run(['python3', 'shared/inline_art.py', 'index.html'], cwd=d, check=True)
p = f'{d}/index.html'
s = open(p).read()
def shot(m):
    i = m.group(1)
    im = Image.open(f'{d}/screens/concept-{i}.png').convert('RGB').resize((1200, 750), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'WEBP', quality=84, method=6)
    return 'src="data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode() + '"'
s = re.sub(r'src="screens/concept-(\d)\.png"', shot, s)
open(p, 'w').write(s)
print('index KB', len(s) // 1024, 'embedded imgs', len(re.findall(r'<img src="data:image/webp', s)))
