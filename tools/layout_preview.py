#!/usr/bin/env python3
"""Offline layout previews from WFF XML with the bundled font outlines.
Not a Wear OS renderer. All live metrics remain unavailable.
Preview-only dependency: fonttools==4.60.2.
"""
from pathlib import Path
import xml.etree.ElementTree as E
import base64, html, json, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

ROOT=Path(__file__).resolve().parents[1]
wf=E.parse(ROOT/'app/src/main/res/raw/watchface.xml').getroot()
fonts={p.stem:TTFont(p) for p in (ROOT/'app/src/main/res/font').glob('*.ttf')}
bg=base64.b64encode((ROOT/'app/src/main/res/drawable-nodpi/background.png').read_bytes()).decode()
checks=[]
gradient_count=0
def q(t): return html.escape(str(t),quote=True)
def paint(color):
    if len(color)==9:return color[0]+color[3:],int(color[1:3],16)/255
    return color,1

def shape_text(value,family,size,x,y,w,h,align='CENTER',auto=False,record=True):
    font=fonts[family];glyphs=font.getGlyphSet();cmap=font.getBestCmap()
    pen=SVGPathPen(glyphs);bounds=BoundsPen(glyphs);cursor=0
    missing=[]
    for char in value:
        if ord(char) not in cmap:
            missing.append(char);continue
        name=cmap[ord(char)]
        glyphs[name].draw(TransformPen(pen,(1,0,0,1,cursor,0)))
        glyphs[name].draw(TransformPen(bounds,(1,0,0,1,cursor,0)))
        cursor+=font['hmtx'][name][0]
    if missing:raise ValueError(f'{family} missing glyphs: {missing}')
    units=font['head'].unitsPerEm
    wanted=size
    if auto and cursor*size/units>w:size=max(12,min(size,w*units/max(cursor,1)))
    scale=size/units;advance=cursor*scale
    if record:
        checks.append({'text':value,'font':family,'requested_size':wanted,'preview_size':round(size,3),
                       'advance':round(advance,3),'box_width':w,'fits_width':advance<=w+.1})
    if not bounds.bounds:return ''
    _,ymin,_,ymax=bounds.bounds
    tx=x if align=='START' else (x+w-advance if align=='END' else x+(w-advance)/2)
    baseline=y+h/2+(ymin+ymax)*scale/2
    return f'<path d="{q(pen.getCommands())}" transform="translate({tx},{baseline}) scale({scale},{-scale})"/>'

def render(e,mode):
    global gradient_count
    a=e.attrib;t=e.tag
    alpha=int(a.get('alpha','255'))
    for v in e.findall('Variant'):
        if mode=='ambient' and v.get('target')=='alpha':alpha=int(v.get('value'))
    if not alpha:return ''
    x=float(a.get('x',0));y=float(a.get('y',0));w=float(a.get('width',480));h=float(a.get('height',480))
    if t=='Condition':
        default=e.find('Default')
        return '' if default is None else ''.join(render(ch,mode) for ch in default)
    if t=='ComplicationSlot':
        empty=e.find("Complication[@type='EMPTY']")
        return f'<g transform="translate({x},{y})">'+''.join(render(ch,mode) for ch in empty)+'</g>'
    if t=='PartImage':
        if e.find('Image').get('resource')=='background':
            return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/png;base64,{bg}"/>'
        return ''
    if t in ('PartText','TimeText'):
        f=e.find('Font') if t=='TimeText' else e.find('Text/Font')
        if f is None:return ''
        size=float(f.get('size'));color,opacity=paint(f.get('color','#DED5C3'))
        config=e if t=='TimeText' else e.find('Text')
        if t=='TimeText':value=wf.find("Metadata[@key='PREVIEW_TIME']").get('value')[:5]
        elif f.find('Template') is not None:
            value='--'
            expressions=[z.get('expression','') for z in f.findall('Template/Parameter')]
            if any('DAY_OF_WEEK_S' in s for s in expressions):value='THU  DEC 10'
            elif any('BATTERY_PERCENT' in s for s in expressions):value='--%'
        else:value=(f.text or '').strip()
        path=shape_text(value,f.get('family'),size,x,y,w,h,config.get('align','CENTER'),config.get('isAutoSize')=='TRUE')
        return f'<g fill="{color}" opacity="{opacity}">{path}</g>'
    if t in ('Rectangle','Ellipse','Line','Arc'):
        fill=e.find('Fill');stroke=e.find('Stroke')
        styles=[]
        defs=''
        if fill is not None:
            gradient=fill.find('LinearGradient')
            if gradient is not None:
                gradient_count+=1;gid=f'gradient_{gradient_count}'
                g=gradient.attrib
                stops=''
                for color,offset in zip(g['colors'].split(),g['positions'].split()):
                    rgb,opacity=paint(color)
                    stops+=f'<stop offset="{offset}" stop-color="{rgb}" stop-opacity="{opacity}"/>'
                defs=f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{g["startX"]}" y1="{g["startY"]}" x2="{g["endX"]}" y2="{g["endY"]}">{stops}</linearGradient></defs>'
                styles += [f'fill="url(#{gid})"']
            else:
                color,opacity=paint(fill.get('color'));styles += [f'fill="{color}"',f'fill-opacity="{opacity}"']
        else:styles += ['fill="none"']
        if stroke is not None:
            color,opacity=paint(stroke.get('color'))
            styles += [f'stroke="{color}"',f'stroke-opacity="{opacity}"',f'stroke-width="{stroke.get("thickness")}"',
                       f'stroke-linecap="{stroke.get("cap","BUTT").lower()}"']
        style=' '.join(styles)
        if t=='Rectangle':return defs+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {style}/>'
        if t=='Ellipse':return f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" {style}/>'
        if t=='Line':return f'<line x1="{a["startX"]}" y1="{a["startY"]}" x2="{a["endX"]}" y2="{a["endY"]}" {style}/>'
        if t=='Arc' and e.find('Transform') is None and float(a['endAngle'])-float(a['startAngle'])==360:
            return f'<ellipse cx="{a["centerX"]}" cy="{a["centerY"]}" rx="{w/2}" ry="{h/2}" {style}/>'
        return ''
    if t in ('Scene','Group','PartDraw','DigitalClock','Compare','Default'):
        sx=float(a.get('scaleX',1));sy=float(a.get('scaleY',1))
        px=float(a.get('pivotX','.5'))*w;py=float(a.get('pivotY','.5'))*h
        transform=f'translate({x+px*(1-sx)},{y+py*(1-sy)}) scale({sx},{sy})'
        return f'<g transform="{transform}" opacity="{alpha/255}">'+''.join(render(ch,mode) for ch in e)+'</g>'
    return ''

for mode in ('active','ambient'):
    content='<svg xmlns="http://www.w3.org/2000/svg" width="960" height="960" viewBox="0 0 480 480"><defs><clipPath id="circle"><circle cx="240" cy="240" r="240"/></clipPath></defs><rect width="480" height="480" fill="black"/><g clip-path="url(#circle)">'+render(wf.find('Scene'),mode)+'</g></svg>'
    (ROOT/f'previews/layout-{mode}.svg').write_text(content)
# All 1,440 possible 24-hour clock strings: prevent clipping from the newly requested font.
clock_checks=[]
f=fonts['orbitron_semibold'];units=f['head'].unitsPerEm;cmap=f.getBestCmap();gs=f.getGlyphSet()
for c in wf.findall('.//DigitalClock'):
    tt=c.find('TimeText');size=float(tt.find('Font').get('size'));max_width=0;max_height=0
    for hour in range(24):
        for minute in range(60):
            value=f'{hour:02d}:{minute:02d}'
            cursor=0;pen=BoundsPen(gs)
            for char in value:
                name=cmap[ord(char)]
                gs[name].draw(TransformPen(pen,(1,0,0,1,cursor,0)))
                cursor+=f['hmtx'][name][0]
            max_width=max(max_width,cursor*size/units)
            max_height=max(max_height,(pen.bounds[3]-pen.bounds[1])*size/units)
    fits=max_width<=float(tt.get('width')) and max_height<=float(tt.get('height'))
    clock_checks.append({'font_size':size,'max_advance':round(max_width,3),'max_ink_height':round(max_height,3),
                         'box':[float(tt.get('width')),float(tt.get('height'))],
                         'horizontal_scale':float(c.get('scaleX',1)),'fits_all_1440_times':fits})
    assert fits,'Orbitron clock clipping'
report={'source':'Bundled font outlines, offline layout; not a WFF runtime screenshot.','static_text':checks,'clocks':clock_checks}
(ROOT/'validation/font-layout-audit.json').write_text(json.dumps(report,indent=2)+'\n')
assert all(c['fits_width'] for c in checks), 'Static label overflow'
print('SVG previews generated with actual bundled glyphs; all live measurements remain --.')
