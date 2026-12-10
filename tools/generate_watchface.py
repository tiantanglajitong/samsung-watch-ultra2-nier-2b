#!/usr/bin/env python3
"""Generate the approved large-type, English WFF 3 face. No data is invented."""
from pathlib import Path
import math
import xml.etree.ElementTree as E

ROOT = Path(__file__).resolve().parents[1]
INK, MUTED, LINE, RED = '#DED5C3', '#BFB7A8', '#716B60', '#C98275'
LABEL_FONT = 'zen_kaku_gothic_new_medium'
DATA_FONT = 'rajdhani_semibold'
CLOCK_FONT = 'orbitron_semibold'
# Match the visible numeral height, not point sizes from two different font families.
# Rajdhani 63pt: 40.509px ink height. Orbitron has 0.721em numeral height.
CLOCK_SIZE = 1.5 * 40.509 / .721

def n(p, tag, **a):
    return E.SubElement(p, tag, {k: str(v) for k, v in a.items()})

def group(p, name, ambient=False):
    g = n(p, 'Group', name=name, x=0, y=0, width=480, height=480, alpha=0 if ambient else 255)
    n(g, 'Variant', mode='AMBIENT', target='alpha', value=255 if ambient else 0)
    return g

def text(p, x, y, w, h, value='', size=14, color=INK, align='CENTER', expr=None,
         family=LABEL_FONT, fmt='%s', auto=True):
    part = n(p, 'PartText', x=x, y=y, width=w, height=h)
    t = n(part, 'Text', align=align, ellipsis='TRUE', maxLines=1, isAutoSize='TRUE' if auto else 'FALSE')
    f = n(t, 'Font', family=family, size=size, color=color)
    if expr is None:
        f.text = value
    else:
        template = n(f, 'Template')
        template.text = fmt
        for expression in ([expr] if isinstance(expr, str) else expr):
            n(template, 'Parameter', expression=expression)
    return part

def draw(p, x=0, y=0, w=480, h=480):
    return n(p, 'PartDraw', x=x, y=y, width=w, height=h)

def line(p, x1, y1, x2, y2, color=LINE, thickness=.8, cap='BUTT'):
    shape = n(p, 'Line', startX=x1, startY=y1, endX=x2, endY=y2)
    n(shape, 'Stroke', color=color, thickness=thickness, cap=cap)

def rect(p, x, y, w, h, color, stroke=False, thickness=1):
    shape = n(p, 'Rectangle', x=x, y=y, width=w, height=h)
    if stroke:
        n(shape, 'Stroke', color=color, thickness=thickness)
    else:
        n(shape, 'Fill', color=color)
    return shape

def ellipse(p, x, y, w, h, color=INK, stroke=False, thickness=1):
    shape = n(p, 'Ellipse', x=x, y=y, width=w, height=h)
    if stroke:
        n(shape, 'Stroke', color=color, thickness=thickness)
    else:
        n(shape, 'Fill', color=color)
    return shape

def when(p, expression, name='available'):
    c = n(p, 'Condition')
    es = n(c, 'Expressions')
    n(es, 'Expression', name=name).text = expression
    return c, n(c, 'Compare', expression=name)

def clock(p, x, y, width, height, size, sx=1, color=INK):
    # Slight horizontal condensation keeps all 24-hour times within the right-side safe area.
    d = n(p, 'DigitalClock', x=x, y=y, width=width, height=height, scaleX=sx, pivotX=0, pivotY=0)
    t = n(d, 'TimeText', x=0, y=0, width=width, height=height, format='hh:mm', hourFormat='24', align='CENTER')
    n(t, 'Font', family=CLOCK_FONT, size=size, color=color)

def date(p, x, y, w, h, size):
    t = text(p, x, y, w, h, size=size, expr=['[DAY_OF_WEEK_S]', '[MONTH_S]', '[DAY]'], fmt='%s  %s %02d', auto=False)
    n(t, 'Localization', locales='en_US')

def icon(p, kind, x, y, size, color=INK):
    g = n(p, 'Group', name=f'icon_{kind}_{x}_{y}', x=x, y=y, width=24, height=24,
          scaleX=size/24, scaleY=size/24, pivotX=0, pivotY=0)
    d = draw(g, w=24, h=24)
    if kind == 'heart':
        line(d, 6, 7, 12, 14, color, 11, 'ROUND')
        line(d, 18, 7, 12, 14, color, 11, 'ROUND')
    elif kind == 'walk':
        ellipse(d, 12, 1, 5, 5, color)
        for a in [(13,8,10,14),(12,9,7,10),(7,10,5,14),(12,10,17,13),(10,14,16,17),(16,17,15,23),(10,14,8,18),(8,18,3,21)]:
            line(d, *a, color, 2.2, 'ROUND')
    elif kind == 'flame':
        for a in [(12,1,10,10),(10,10,7,6),(7,6,4,14),(4,14,6,20),(6,20,12,23),(12,23,18,20),(18,20,20,14),(20,14,16,8),(16,8,15,13),(15,13,12,1)]:
            line(d, *a, color, 1.8, 'ROUND')
    elif kind == 'pin':
        ellipse(d, 5, 2, 14, 14, color, stroke=True, thickness=2)
        ellipse(d, 10, 7, 4, 4, color)
        line(d, 6, 12, 12, 23, color, 2)
        line(d, 18, 12, 12, 23, color, 2)
    elif kind == 'mountain':
        for a in [(1,21,9,8),(9,8,14,16),(10,12,16,3),(16,3,23,21),(1,21,23,21),(13,8,16,11),(16,11,18,8)]:
            line(d, *a, color, 1.4)
    elif kind == 'sun_event':
        # A single neutral horizon icon; the system chooses the next event.
        points = [(12 + 7*math.cos(math.pi+i*math.pi/16),
                   18 + 7*math.sin(math.pi+i*math.pi/16)) for i in range(17)]
        for a, b in zip(points, points[1:]):
            line(d, *a, *b, color, 1.3)
        for i in range(7):
            angle = math.pi+i*math.pi/6
            line(d, 12+10*math.cos(angle), 18+10*math.sin(angle),
                 12+12*math.cos(angle), 18+12*math.sin(angle), color, 1.2)
        line(d, 0, 18, 24, 18, color, 1.3)
        line(d, 3, 21, 21, 21, color, 1)
    elif kind == 'thermometer':
        ellipse(d, 7, 14, 10, 9, color, stroke=True, thickness=1.3)
        for a in [(9,15,9,4),(9,4,10,2),(10,2,14,2),(14,2,15,4),(15,4,15,15)]:
            line(d, *a, color, 1.3, 'ROUND')
        line(d, 12, 6, 12, 18, color, 1.6, 'ROUND')
        ellipse(d, 10, 16, 4, 5, color)
    return g

def progress_ring(p, cx, cy, diameter, expression):
    d = draw(p, w=33, h=49)
    a = n(d, 'Arc', centerX=cx, centerY=cy, width=diameter, height=diameter, startAngle=0, endAngle=360)
    n(a, 'Stroke', color=INK, thickness=2, cap='ROUND')
    n(a, 'Transform', target='endAngle', value=expression)

def metric_slot(sid, name, x, y, w, h, unit, default=None, steps=False, value_size=31, provider=None):
    # Exclude image-only shortcuts: the user wants visible values.
    kinds = ['SHORT_TEXT', 'LONG_TEXT', 'RANGED_VALUE', 'GOAL_PROGRESS', 'EMPTY']
    s = n(scene, 'ComplicationSlot', slotId=sid, name=name, x=x, y=y, width=w, height=h,
          supportedTypes=' '.join(kinds), displayName=f'@string/slot_{sid}', isCustomizable='TRUE')
    n(s, 'BoundingBox', x=0, y=0, width=w, height=h)
    n(s, 'Variant', mode='AMBIENT', target='alpha', value=0)
    if default:
        n(s, 'DefaultProviderPolicy', defaultSystemProvider=default, defaultSystemProviderType='SHORT_TEXT')
    elif provider:
        n(s, 'DefaultProviderPolicy', primaryProvider=provider, primaryProviderType='SHORT_TEXT',
          defaultSystemProvider='EMPTY', defaultSystemProviderType='EMPTY')
    # Keep values from the provider. System heart-rate/step labels use our English units.
    # Other providers retain subtitles so their units are not guessed.
    left = 35 if steps else 0
    for kind in kinds:
        c = n(s, 'Complication', type=kind)
        if kind == 'EMPTY':
            text(c, left, 0, w-left, 32, '--', size=value_size, family=DATA_FONT)
            text(c, left, 32, w-left, 17, unit, size=12, color=MUTED, auto=False)
            continue
        values, has_text = when(c, 'textLength([COMPLICATION.TEXT]) > 0', 'has_text')
        text(has_text, left, 0, w-left, 32, size=value_size, expr='[COMPLICATION.TEXT]', family=DATA_FONT)
        missing = n(values, 'Default')
        numeric = {'RANGED_VALUE':'[COMPLICATION.RANGED_VALUE_VALUE]', 'GOAL_PROGRESS':'[COMPLICATION.GOAL_PROGRESS_VALUE]'}.get(kind)
        if numeric:
            text(missing, left, 0, w-left, 32, size=value_size, expr=numeric, family=DATA_FONT)
        else:
            text(missing, left, 0, w-left, 32, '--', size=value_size, family=DATA_FONT)
        if default:
            text(c, left, 32, w-left, 17, unit, size=12, color=MUTED, auto=False)
        else:
            subtitle, present = when(c, 'textLength([COMPLICATION.TITLE]) > 0', 'has_title')
            text(present, left, 32, w-left, 17, size=12, expr='[COMPLICATION.TITLE]', color=MUTED)
        if steps and numeric:
            if kind == 'RANGED_VALUE':
                valid = '[COMPLICATION.RANGED_VALUE_MAX] > [COMPLICATION.RANGED_VALUE_MIN]'
                expression = 'clamp(([COMPLICATION.RANGED_VALUE_VALUE] - [COMPLICATION.RANGED_VALUE_MIN]) / ([COMPLICATION.RANGED_VALUE_MAX] - [COMPLICATION.RANGED_VALUE_MIN]), 0, 1) * 360'
            else:
                valid = '[COMPLICATION.GOAL_PROGRESS_TARGET_VALUE] > 0'
                expression = 'clamp([COMPLICATION.GOAL_PROGRESS_VALUE] / [COMPLICATION.GOAL_PROGRESS_TARGET_VALUE], 0, 1) * 360'
            _, available = when(c, valid, 'valid_goal')
            progress_ring(available, 16, 24, 31, expression)
    return s

def single_value_slot(sid, name, x, y, w, h, empty, left, default=None):
    """One provider text value; no provider title, image, or guessed numeric unit."""
    kinds = ['SHORT_TEXT', 'LONG_TEXT', 'RANGED_VALUE', 'EMPTY']
    s = n(scene, 'ComplicationSlot', slotId=sid, name=name, x=x, y=y, width=w, height=h,
          supportedTypes=' '.join(kinds), displayName=f'@string/slot_{sid}', isCustomizable='TRUE')
    n(s, 'BoundingBox', x=0, y=0, width=w, height=h)
    n(s, 'Variant', mode='AMBIENT', target='alpha', value=0)
    if default:
        n(s, 'DefaultProviderPolicy', defaultSystemProvider=default, defaultSystemProviderType='SHORT_TEXT')
    for kind in kinds:
        c = n(s, 'Complication', type=kind)
        if kind == 'EMPTY':
            text(c, left, 0, w-left, h, empty, size=27, family=LABEL_FONT)
        else:
            values, present = when(c, 'textLength([COMPLICATION.TEXT]) > 0', 'has_text')
            # The provider supplies one time or a temperature with its own unit.
            # Suppress TITLE: it may contain a localized Chinese label.
            text(present, left, 0, w-left, h, size=27,
                 expr='[COMPLICATION.TEXT]', family=LABEL_FONT)
            text(n(values, 'Default'), left, 0, w-left, h, empty, size=27, family=LABEL_FONT)
    return s

def weather_icon(p, x, y, style):
    g = n(p, 'Group', name=f'weather_{style}', x=x, y=y, width=34, height=34)
    d = draw(g, w=34, h=34)
    if style in ('sun', 'partly'):
        ellipse(d, 15, 4, 13, 13, INK)
        for i in range(8):
            a = math.radians(i*45)
            line(d, 21.5+9*math.cos(a), 10.5+9*math.sin(a), 21.5+12*math.cos(a), 10.5+12*math.sin(a), INK, 1.4)
    if style != 'sun':
        ellipse(d, 2, 13, 17, 15, INK)
        ellipse(d, 11, 9, 18, 19, INK)
        ellipse(d, 22, 16, 11, 12, INK)
        rect(d, 9, 21, 18, 7, INK)
    if style == 'rain':
        for x1 in (9, 18, 27):
            line(d, x1, 30, x1-2, 34, INK, 1.2)
    elif style == 'snow':
        for x1 in (9, 24):
            line(d, x1-2, 32, x1+2, 32, INK, 1)
            line(d, x1, 30, x1, 34, INK, 1)
    elif style == 'thunder':
        line(d, 19, 24, 15, 30, RED, 2)
        line(d, 15, 30, 20, 30, RED, 2)
        line(d, 20, 30, 16, 35, RED, 2)
    elif style == 'fog':
        line(d, 3, 31, 31, 31, MUTED, 1.3)
        line(d, 7, 34, 26, 34, MUTED, 1.3)

wf = E.Element('WatchFace', width='480', height='480', clipShape='CIRCLE')
n(wf, 'Metadata', key='CLOCK_TYPE', value='DIGITAL')
n(wf, 'Metadata', key='PREVIEW_TIME', value='10:08:00')
scene = n(wf, 'Scene', backgroundColor='#000000')
active = group(scene, 'interactive')
bg = n(active, 'PartImage', x=0, y=0, width=480, height=480)
n(bg, 'Image', resource='background')
d = draw(active)
shade = rect(d, 0, 0, 480, 480, '#FF000000')
n(shade.find('Fill'), 'LinearGradient', startX=0, startY=180, endX=0, endY=425,
  colors='#00000000 #35000000 #A0000000', positions='0 0.4 1')
ellipse(d, 4, 4, 472, 472, LINE, stroke=True, thickness=.9)
for i in range(60):
    a = math.radians(i*6-90)
    r = 221 if i%5 == 0 else 225
    line(d, round(240+r*math.cos(a),2), round(240+r*math.sin(a),2),
         round(240+230*math.cos(a),2), round(240+230*math.sin(a),2), MUTED, 1.1 if i%5 == 0 else .7)
line(d, 235, 12, 240, 21, INK, 2)
line(d, 240, 21, 245, 12, INK, 2)
line(d, 235, 12, 245, 12, INK, 2)
line(d, 211, 257, 449, 257, MUTED, .8)
line(d, 319, 275, 319, 318, LINE, .7)
line(d, 80, 334, 431, 334, MUTED, .8)
line(d, 270, 352, 270, 397, LINE, .7)
for offset in (0, 4, 8):
    line(d, 363, 78-offset, 352-offset, 91+offset, INK, .8)
    line(d, 363, 78-offset, 374+offset, 91+offset, INK, .8)
line(d, 363, 68, 363, 105, INK, 1)
text(active, 313, 103, 106, 24, 'YoRHa', size=23, auto=False)
text(active, 310, 127, 113, 14, 'E X P E D I T I O N', size=10, auto=False)
rect(d, 374, 146, 18, 9, INK, stroke=True, thickness=1)
rect(d, 392, 149, 2, 3, INK)
text(active, 397, 140, 43, 21, size=15, expr='[BATTERY_PERCENT]', fmt='%d%%', auto=False)
clock(active, 197, 157, 310, 78, CLOCK_SIZE, sx=.84)
date(active, 243, 232, 189, 22, 17)

text(active, 31, 241, 116, 21, 'WEATHER', size=13, align='START', auto=False)
weather, available = when(active, '[WEATHER.IS_AVAILABLE] == 1')
# WFF string expressions use double quotes; single quotes were displayed literally.
# Put each unit directly in its format instead, keeping temperature a numeric parameter.
temperature_units, celsius = when(available, '[WEATHER.TEMPERATURE_UNIT] == 1', 'celsius')
text(celsius, 66, 268, 84, 31, size=27, expr='[WEATHER.TEMPERATURE]', fmt='%d°C')
unit_expressions = temperature_units.find('Expressions')
n(unit_expressions, 'Expression', name='fahrenheit').text = '[WEATHER.TEMPERATURE_UNIT] == 2'
fahrenheit = n(temperature_units, 'Compare', expression='fahrenheit')
text(fahrenheit, 66, 268, 84, 31, size=27, expr='[WEATHER.TEMPERATURE]', fmt='%d°F')
text(n(temperature_units, 'Default'), 66, 268, 84, 31, size=27, expr='[WEATHER.TEMPERATURE]', fmt='%d°')
styles = {'sun':(1,8), 'cloud':(2,), 'fog':(3,13,15), 'rain':(4,6,12), 'snow':(5,7,10,11), 'thunder':(9,), 'partly':(14,)}
for style, codes in styles.items():
    _, yes = when(available, ' || '.join(f'[WEATHER.CONDITION] == {code}' for code in codes), f'condition_{style}')
    weather_icon(yes, 28, 264, style)
_, unknown = when(available, '[WEATHER.CONDITION] == 0', 'unknown_condition')
text(unknown, 28, 269, 34, 29, '?', size=25, auto=False)
forecast, fv = when(available, '[WEATHER.DAYS.0.IS_AVAILABLE] == 1')
text(fv, 31, 305, 119, 19, size=13, expr=['[WEATHER.DAYS.0.TEMPERATURE_HIGH]', '[WEATHER.DAYS.0.TEMPERATURE_LOW]'], fmt='H %d°  L %d°')
text(n(forecast, 'Default'), 31, 305, 119, 19, 'H --°  L --°', size=13, color=MUTED, auto=False)
_, error = when(available, '[WEATHER.IS_ERROR] == 1', 'weather_error')
text(error, 143, 268, 9, 17, '!', size=14, color=RED, auto=False)
unavailable = n(weather, 'Default')
text(unavailable, 66, 268, 84, 31, '--°', size=27)
text(unavailable, 28, 269, 34, 29, '?', size=25, color=MUTED, auto=False)
text(unavailable, 31, 305, 119, 19, 'H --°  L --°', size=13, color=MUTED, auto=False)

text(active, 213, 266, 98, 20, 'HEART RATE', size=13, auto=False)
icon(active, 'heart', 218, 292, 25, RED)
metric_slot(1, 'heart_rate', 246, 286, 67, 52, 'bpm', default='HEART_RATE', value_size=33)
text(active, 337, 266, 98, 20, 'STEPS', size=13, auto=False)
ellipse(d, 338, 293, 31, 31, MUTED, stroke=True, thickness=2)
icon(active, 'walk', 344, 298, 19)
metric_slot(4, 'steps', 337, 284, 104, 53, 'steps', default='STEP_COUNT', steps=True, value_size=33)

text(active, 104, 344, 152, 20, 'SUNRISE / SUNSET', size=13, auto=False)
icon(active, 'sun_event', 126, 371, 32)
# Exactly one cell and one time. SUNRISE_SUNSET provides the next event.
single_value_slot(18, 'sunrise_sunset', 118, 367, 140, 40, '--:--', 42,
                  default='SUNRISE_SUNSET')
text(active, 298, 344, 96, 20, 'FEELS LIKE', size=13, auto=False)
icon(active, 'thermometer', 305, 371, 24)
# WFF has no native feels-like field/default provider. Select the weather
# provider confirmed available by the user; never substitute normal temperature.
# Align the value with the thermometer ink and tighten the icon/value gap.
single_value_slot(19, 'feels_like', 292, 363, 110, 40, '--°', 32)

aod = group(scene, 'ambient', ambient=True)
clock(aod, 107, 200, 310, 76, CLOCK_SIZE, sx=.86, color='#BDB5A5')
date(aod, 150, 291, 180, 20, 15)

E.indent(wf, space='  ')
E.ElementTree(wf).write(ROOT/'app/src/main/res/raw/watchface.xml', encoding='utf-8', xml_declaration=True)
strings = E.Element('resources')
n(strings, 'string', name='app_name').text = 'YoRHa Expedition Weather'
for sid, label in [(1,'Heart rate'), (4,'Steps'), (18,'Sunrise / sunset'), (19,'Feels like')]:
    n(strings, 'string', name=f'slot_{sid}').text = f'{sid:02d} · {label}'
E.indent(strings, space='  ')
E.ElementTree(strings).write(ROOT/'app/src/main/res/values/strings.xml', encoding='utf-8', xml_declaration=True)
print('Generated WFF 3 weather edition: single sunrise/sunset value, feels-like slot, English labels, minimal AOD.')
