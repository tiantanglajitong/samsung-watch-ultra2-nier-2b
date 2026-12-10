# 格式、兼容性和限制

核查日期：2026-12-10。本版为 Weather 1.3.1。

本工程使用 WFF 3，最低 API 35 / Wear OS 5.1。继续使用已验证的 JDK 17、AGP 8.7.3、Gradle 8.9、Build Tools 35.0.0。APK 是纯资源表盘，无 DEX、数据采集服务和网络客户端。

应用名 YoRHa Expedition Weather，包名 com.yorha.expedition.weather。安装不会覆盖 com.yorha.expedition 的 1.2；本版也不依赖 com.yorha.expedition.data。

当前官方文档包含 WFF 5；本版布局与接口均使用 WFF 3 已有功能。日出／日落采用公开默认系统组件，体感温度需要选择可用的文字来源。完整接口说明见 DATA_INTEGRATION.md。

用户提供的 Weather 1.3 实机照片已显示日出／日落时间和体感温度读数。1.3.1 只修改体感温度位置，用户随后反馈调整可用；没有据此认定刷新、续航及长期 AOD 已完成测试。

AOD 只显示时间、日期。规范、内存、字体、圆屏边界和安装包检查结果见 VALIDATION.md。

## 官方资料

- [WFF 版本与最低系统](https://developer.android.com/training/wearables/wff)
- [SourceType](https://developer.android.com/reference/wear-os/wff/common/attributes/source-type)
- [默认来源](https://developer.android.com/reference/wear-os/wff/complication/default-provider-policy)
- [自定义字体](https://developer.android.com/reference/wear-os/wff/group/part/text/font)
- [AOD 设计要求](https://developer.android.com/training/wearables/wff/ambient)
- [内存要求](https://developer.android.com/training/wearables/wff/memory-usage)
- [官方验证工具版本](https://github.com/google/watchface/tree/111c649240761936879f559d4b55effbcf631696)

原始设计文件在 ORIGINAL_DESIGN.md。后续确认以 DESIGN_CHANGES.md 为准。
