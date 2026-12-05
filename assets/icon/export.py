import json, os, sys
from PIL import Image, ImageDraw
R=sys.argv[1]; W=sys.argv[2]
full=Image.open(f'{W}/full.png').convert('RGBA'); fg=Image.open(f'{W}/foreground.png').convert('RGBA'); mk=Image.open(f'{W}/maskable.png').convert('RGBA')
def rs(im,n): return im.resize((n,n),Image.LANCZOS)
def rounded(im,n):
    big=rs(im,n*4); m=Image.new('L',big.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,n*4-1,n*4-1],radius=int(n*4*0.2),fill=255)
    big.putalpha(m); return big.resize((n,n),Image.LANCZOS)
res=f'{R}/android/app/src/main/res'
for d,n in dict(mdpi=48,hdpi=72,xhdpi=96,xxhdpi=144,xxxhdpi=192).items():
    rounded(full,n).save(f'{res}/mipmap-{d}/ic_launcher.png')
    rs(fg,n*108//48).save(f'{res}/mipmap-{d}/ic_launcher_foreground.png')
os.makedirs(f'{res}/mipmap-anydpi-v26',exist_ok=True)
open(f'{res}/mipmap-anydpi-v26/ic_launcher.xml','w').write('''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
''')
open(f'{res}/values/ic_launcher_background.xml','w').write('''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">#5E3D2A</color>
</resources>
''')
ios=f'{R}/ios/Runner/Assets.xcassets/AppIcon.appiconset'
for i in json.load(open(f'{ios}/Contents.json'))['images']:
    n=round(float(i['size'].split('x')[0])*int(i['scale'][0]))
    rs(full,n).convert('RGB').save(f"{ios}/{i['filename']}")
web=f'{R}/web'
rounded(full,16).save(f'{web}/favicon.png')
for n in (192,512):
    rounded(full,n).save(f'{web}/icons/Icon-{n}.png'); rs(mk,n).save(f'{web}/icons/Icon-maskable-{n}.png')
