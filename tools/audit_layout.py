#!/usr/bin/env python3
"""Report circular bounds and an AOD coverage upper bound from the actual XML."""
from pathlib import Path
import xml.etree.ElementTree as E
import math,json
r=Path(__file__).resolve().parents[1]
root=E.parse(r/'app/src/main/res/raw/watchface.xml').getroot()
slots=root.findall('Scene/ComplicationSlot')
results=[]
for s in slots:
    x,y,w,h=[float(s.get(k)) for k in ['x','y','width','height']]
    radius=max(math.hypot(px-240,py-240) for px in [x,x+w] for py in [y,y+h])
    results.append({'slot':s.get('slotId'),'bounds':[x,y,w,h],'furthest_corner':round(radius,3),'inside_circle':radius<=240})
aod=root.find("Scene/Group[@name='ambient']")
area=0
bounds=[]
for e in aod:
    if e.tag in ('PartText','DigitalClock'):
        x,y,w,h=[float(e.get(k)) for k in ['x','y','width','height']]
        sx,sy=float(e.get('scaleX',1)),float(e.get('scaleY',1))
        x+=float(e.get('pivotX','.5'))*w*(1-sx)
        y+=float(e.get('pivotY','.5'))*h*(1-sy)
        w*=sx;h*=sy
        # Two logical pixels of padding on every side, including scaled clock geometry.
        area+=(w+4)*(h+4);bounds.append([x-2,y-2,w+4,h+4])
    if e.tag=='PartDraw':
        for l in e.findall('Line'):
            length=math.hypot(float(l.get('endX'))-float(l.get('startX')),float(l.get('endY'))-float(l.get('startY')))
            area+=(length+4)*(float(l.find('Stroke').get('thickness'))+4)
report={'slot_count':len(slots),'slots':results,'aod_padded_rectangles':bounds,'aod_area_upper_bound':area,'circle_area':math.pi*240**2,'aod_upper_bound_percent':round(100*area/(math.pi*240**2),3),'method':'Conservative sum of full text bounding rectangles plus 2px padding, not a battery-life measurement.'}
(r/'validation/layout-aod-audit.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
assert len(slots)<=8 and all(s['inside_circle'] for s in results)
assert {s.get('slotId') for s in slots}=={'1','4','18','19'}
assert area/(math.pi*240**2)<0.15
