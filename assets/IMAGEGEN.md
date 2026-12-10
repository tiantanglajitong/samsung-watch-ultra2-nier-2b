# 干净背景

工具：内置 `image_gen.imagegen`，编辑模式；没有使用 CLI / API fallback。

输入：用户提供的 `a_circular_high_contrast_sci_fi_anime_watch_face.png`。
输出：`background_clean.png`。用 macOS `sips -z 480 480` 生成 APK 内的 `res/drawable-nodpi/background.png`。
检查：人物、Pod、废墟和花朵保留；所有固定时间、日期、天气、健康数值、指南针、航班文字、刻度和外圈均已移除。动态内容由 WFF 单独绘制。右侧较暗，便于读数。

实际提交的提示词：

```text
Use case: precise-object-edit. Asset type: production background texture for a circular 480x480 Wear OS watch face. Edit the attached reference. Preserve the exact composition, adult 2B character on the left, white bob hair, black blindfold and black outfit, sword, ruined industrial setting, floating Pod at top, white flowers lower left, muted monochrome cinematic look. Remove ALL UI overlay elements: all time digits, date, weather, city, battery, quotes, health icons/numbers, step ring, compass, flight data, page dots, logos, letters, ALL tick marks and circular bezel/outline. Inpaint those areas with natural dark ruined background. No text, no logos, no numbers, no icons, no gauges anywhere. Keep the right half from x=48% downward through bottom-right very dark near black with subdued texture so real dynamic data can later be drawn clearly. Keep face on upper-left, preserve image subject. Square image, full bleed artwork (remove circular black corners and ring, extend background naturally), no mockup or watch hardware. Private fan-art background asset. Output a single clean square artwork.
```
