# Fonts used in YoRHa Expedition Weather 1.3.1

All three fonts are distributed under the SIL Open Font License. Corresponding license files are included in this project. No Chinese fallback font is bundled.

| Interface role | Font | Source | License file |
|---|---|---|---|
| Main clock | Orbitron, weight 600 | [Google Fonts original variable font](https://raw.githubusercontent.com/google/fonts/main/ofl/orbitron/Orbitron%5Bwght%5D.ttf) | Orbitron-OFL.txt |
| Health and activity numbers | Rajdhani SemiBold | [Google Fonts Rajdhani](https://github.com/google/fonts/tree/main/ofl/rajdhani) | ../Rajdhani-OFL.txt |
| Date, weather, labels, units and decoration | Zen Kaku Gothic New Medium | [Google Fonts static font](https://raw.githubusercontent.com/google/fonts/main/ofl/zenkakugothicnew/ZenKakuGothicNew-Medium.ttf) | ZenKakuGothicNew-OFL.txt |

The Orbitron variable source is retained as Orbitron-variable.ttf. tools/prepare_fonts.py uses fonttools 4.60.2 to instantiate weight 600. To respect the reserved font name, the derived font's internal family name is YoRHa Clock and its style is SemiBold. The glyph outlines remain the Orbitron weight-600 design. The Android resource name is orbitron_semibold.ttf.

Rajdhani SemiBold is the interpretation of the requested “Rajdhani S”. Zen Kaku Gothic New Medium is packaged as a static font. Normal APK builds use the prebuilt files in app/src/main/res/font and do not require fonttools.

SHA256SUMS.txt at the project root records checksums of the source font, bundled fonts, and licenses alongside the rest of the delivery.
