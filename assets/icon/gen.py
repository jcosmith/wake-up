import math, sys
def content(scale):
    # stopwatch dial with progress arc and a coffee bean, centered at 512,512
    r=250; a=300  # arc degrees
    ang=math.radians(a-90)
    ex,ey=r*math.cos(ang), r*math.sin(ang)
    return f'''<g transform="translate(512 512) scale({scale})">
  <rect x="-46" y="-345" width="92" height="44" rx="14" fill="#F3E6D3"/>
  <rect x="-18" y="-310" width="36" height="40" fill="#F3E6D3"/>
  <g transform="rotate(45)"><rect x="-20" y="-300" width="40" height="40" rx="10" fill="#F3E6D3"/></g>
  <circle r="{r}" fill="url(#cup)"/>
  <circle r="{r}" fill="none" stroke="#F3E6D3" stroke-opacity="0.28" stroke-width="40"/>
  <path d="M0 {-r} A{r} {r} 0 1 1 {ex:.1f} {ey:.1f}" fill="none" stroke="#E8A95B" stroke-width="40" stroke-linecap="round"/>
  <g transform="rotate(-30)">
    <ellipse rx="92" ry="128" fill="#F3E6D3"/>
    <path d="M -6 -118 C 42 -60, -42 -10, 6 30 C 40 60, 10 100, 4 118" fill="none" stroke="#4A3022" stroke-width="22" stroke-linecap="round"/>
  </g>
</g>'''
defs='''<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A5238"/><stop offset="1" stop-color="#4A3022"/></linearGradient>
 <radialGradient id="cup" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stop-color="#5E3D2A"/><stop offset="1" stop-color="#3A2418"/></radialGradient>
</defs>'''
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">{defs}{body}</svg>'
open('full.svg','w').write(svg('<rect width="1024" height="1024" fill="url(#bg)"/>'+content(1.22)))
open('foreground.svg','w').write(svg(content(0.9)))
# maskable/web: smaller content on bg
open('maskable.svg','w').write(svg('<rect width="1024" height="1024" fill="url(#bg)"/>'+content(0.95)))
