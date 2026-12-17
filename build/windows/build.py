"""Construit OnePixelLess-Windows.zip (Neutralino 6.4.0, polices incluses, hors ligne).
index.html = chargeur (loader.html) qui lance game.html ou la mise à jour téléchargée depuis GitHub.
Usage, depuis build/windows : npm install && python3 build.py
"""
import base64, json, os, re, shutil, subprocess, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
NEU_VER = '6.4.0'
os.chdir(HERE)

# 1. Binaire Neutralino
if not os.path.exists('neu/neutralino-win_x64.exe'):
    url = f'https://github.com/neutralinojs/neutralinojs/releases/download/v{NEU_VER}/neutralinojs-v{NEU_VER}.zip'
    urllib.request.urlretrieve(url, 'neu.zip')
    zipfile.ZipFile('neu.zip').extractall('neu')

# 2. Page du jeu avec polices embarquées
html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
fonts = [('Press Start 2P', None, '@fontsource/press-start-2p/files/press-start-2p-latin-400-normal.woff2'),
         ('Silkscreen', 400, '@fontsource/silkscreen/files/silkscreen-latin-400-normal.woff2'),
         ('Silkscreen', 700, '@fontsource/silkscreen/files/silkscreen-latin-700-normal.woff2'),
         ('VT323', None, '@fontsource/vt323/files/vt323-latin-400-normal.woff2')]
css = '<style>' + ''.join(
    '@font-face{font-family:"%s";%ssrc:url(data:font/woff2;base64,%s) format("woff2");font-display:block}' % (
        n, ('font-weight:%d;' % w if w else ''), base64.b64encode(open('node_modules/' + p, 'rb').read()).decode())
    for n, w, p in fonts) + '</style>'
html = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*', '', html)
html = re.sub(r'<link href="https://fonts.googleapis.com/css2[^>]*>', css, html)

version = re.search(r"const VERSION='([\d.]+)'", html).group(1)
shutil.rmtree('app', ignore_errors=True)
os.makedirs('app/resources')
open('app/resources/game.html', 'w', encoding='utf-8').write(html)
shutil.copy('loader.html', 'app/resources/index.html')
for f in ('logo.webp', 'studio.webp'):
    shutil.copy(os.path.join(ROOT, f), 'app/resources/')
from PIL import Image
logo = Image.open(os.path.join(ROOT, 'logo.webp')).convert('RGBA')
sq = Image.new('RGBA', (max(logo.size),) * 2, (0, 0, 0, 0))
sq.paste(logo, ((sq.width - logo.width) // 2, (sq.height - logo.height) // 2), logo)
sq.resize((256, 256), Image.LANCZOS).save('app/resources/icon.png')
cfg = json.load(open('neutralino.config.json'))
cfg['version'] = version
json.dump(cfg, open('app/neutralino.config.json', 'w'), indent=2)

# 3. Archive des ressources + icône et version de l'exe
subprocess.run(['npx', 'asar', 'pack', 'app', 'resources.neu'], check=True)
maj, mi, pa = (version.split('.') + ['0', '0'])[:3]
src = open('seticon.mjs').read()
src = re.sub(r'setFileVersion\([\d,]+\)', f'setFileVersion({maj},{mi},{pa},0,1033)', src)
src = re.sub(r'setProductVersion\([\d,]+\)', f'setProductVersion({maj},{mi},{pa},0,1033)', src)
open('seticon.mjs', 'w').write(src)
subprocess.run(['node', 'seticon.mjs'], check=True)
subprocess.run(['node', 'embed.cjs'], check=True)  # resources.neu intégré : un seul .exe

# 4. Zip final
d = 'dist/One Pixel Less'
shutil.rmtree('dist', ignore_errors=True)
os.makedirs(d)
shutil.copy('OnePixelLess.exe', d)
txt = re.sub(r'version [\d.]+', f'version {version}', open('LISEZMOI.txt', encoding='utf-8').read())
open(os.path.join(d, 'LISEZMOI.txt'), 'w', encoding='utf-8').write(txt)
with zipfile.ZipFile('OnePixelLess-Windows.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for base, _, files in os.walk('dist'):
        for f in files:
            p = os.path.join(base, f)
            z.write(p, os.path.relpath(p, 'dist'))
print('OK', version, '->', os.path.join(HERE, 'OnePixelLess.exe'), '+ OnePixelLess-Windows.zip')
