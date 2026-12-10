# 1.3.1 验证结果

日期：2026-12-10（北京时间）。包名 com.yorha.expedition.weather，版本 1.3.1，versionCode 14。

本次只把 FEELS LIKE 的文字组件向左移动 8、向上移动 4 个逻辑像素。图标、标题、字库、数据来源、组件编号和 AOD 均不变。

| 项目 | 结果 | 证据 |
|---|---|---|
| APK 构建 | BUILD SUCCESSFUL | validation/gradle-build.txt |
| Android Lint | 0 errors, 8 warnings | validation/lint-results-debug.txt |
| 官方 WFF 3 | 通过 | validation/wff-validation.txt |
| 官方内存检查 | 通过 | validation/memory-validation.txt |
| 纯资源及 XML 一致性 | 无 DEX，包内 XML 与已验证源码一致 | validation/apk-content.json |
| APK 签名与 ZIP 对齐 | 通过；签名与 1.3 相同 | validation/apk-signature.txt、apk-alignment.txt |
| 安装身份 | 包名不变，版本号升至 14 | validation/apk-badging.txt |
| 圆屏及 AOD | 4 个组件在圆内；AOD 面积保守上限 14.404% | validation/layout-aod-audit.json |
| 字体和预览 | 工程已有检查通过；已查看正常布局预览 | validation/font-layout-audit.json、previews/ |

8 条 Lint 警告与上一版相同：7 条 WFF 资源未使用提示、1 条缩略图形状提示。未关闭检查或忽略错误。

## 显示位置

原文字框中心 (371, 387)，现为 (363, 383)，温度计可见图形的中心约为 (317, 383.5)。数字主体高度更接近图标，横向间距缩短。组件宽度和字号未变，各文字数据类型和无数据占位共用新位置。只读检查未发现布局或兼容问题。

预览来自工程 XML 和真实字库，不是三星手表截图。测量数据使用占位符。用户的 1.3 照片已经显示日出／日落和体感温度读数；用户反馈本次调整可用；未进行完整的设备刷新、续航或长期 AOD 测试。

没有新增单元测试。执行现有 tools/build.sh，完成构建、Lint、官方格式与内存检查、纯资源和圆屏检查。对交付 APK 另执行 apksigner verify、zipalign -c、aapt2 dump badging，核对签名、安装格式和版本。

## 安装包

同包名、同签名、相同组件编号支持直接覆盖 Weather 1.3，保留已有数据来源设置。不要先卸载。已保存的 1.2 最终版未修改。用户安装步骤见 DEVICE_CHECKLIST.md。

- APK：YoRHa_Expedition_Weather_1.3.1_debug.apk
- SHA-256：50587b173cc0c8c6c758114d32af8c703f4f892e87564712aefca59ea7ea6e5c
- 证书 SHA-256：b2bdc362a4047dbdd69be908ac4b21878442d0fe4eca5f9cbc538ac61499ef34
- 私人侧载调试签名，不是商店发布包。

GitHub 中的验证日志仅移除了本机绝对目录，结果和数值未修改。原始日志保存在本地交付工程中。
