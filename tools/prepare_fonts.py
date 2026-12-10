#!/usr/bin/env python3
"""Optional: recreate the bundled static Orbitron instance. Requires fonttools==4.60.2."""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

root = Path(__file__).resolve().parents[1]
font = instantiateVariableFont(TTFont(root/'assets/fonts/Orbitron-variable.ttf'), {'wght': 600}, inplace=False)
# The upstream OFL reserves the Orbitron family name for modified distributions.
# Keep original outlines at weight 600; use a distinct internal name for this static derivative.
names = {1:'YoRHa Clock', 2:'SemiBold', 3:'YoRHa Clock SemiBold 600', 4:'YoRHa Clock SemiBold',
         6:'YoRHaClock-SemiBold', 16:'YoRHa Clock', 17:'SemiBold'}
for rec in font['name'].names:
    if rec.nameID in names:
        rec.string = names[rec.nameID].encode(rec.getEncoding())
font.save(root/'app/src/main/res/font/orbitron_semibold.ttf')
print('Static 600-weight Orbitron outlines saved as orbitron_semibold.ttf.')
