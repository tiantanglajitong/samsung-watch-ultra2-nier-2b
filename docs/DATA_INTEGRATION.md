# 日出日落与体感温度的来源

核查日期：2026-12-10。

## 日出／日落

位置 ID 18。默认使用公开系统来源 SUNRISE_SUNSET / SHORT_TEXT。官方定义为根据当前位置和时区，提供下一次日出或日落的时间。只绘制一个图标和一个来源值。

没有在表盘中自算太阳时间，没有拆成日出和日落两个槽。无值时显示 --:--。

## 体感温度

位置 ID 19。使用用户已在手表选择器中找到的体感温度文字来源。

官方 WFF 3 SourceType 没有体感温度字段，公开系统默认来源也没有 FEELS_LIKE 编号。不能用普通 WEATHER.TEMPERATURE 当体感温度，也不猜测三星私有组件名，因此需要在编辑器中选择一次来源。

使用 COMPLICATION.TEXT 原样显示来源值，支持 SHORT_TEXT、LONG_TEXT 和带文字的 RANGED_VALUE。没有文字时显示 --°，不将任意范围数值当成温度，也不预设 °C / °F。

不显示来源的 TITLE，固定标签 SUNRISE / SUNSET 与 FEELS LIKE 全英文。来源值本身若含本地语言，WFF 不能保证把已格式化的文字翻译成英文。字体由表盘指定；没有使用来源的整块图片。

## 两种天气数据分别判断

左侧普通天气由原生 WEATHER.IS_AVAILABLE / IS_ERROR 判断。右侧体感温度是独立数据组件，按自己的 EMPTY / TEXT 判断，不能把普通天气可用当成体感温度已有值。

两个底部槽支持编辑，可更换兼容的文字来源。没有虚构读数，没有增加后台采集程序或网络权限。

## 官方资料

- [WFF SourceType 字段](https://developer.android.com/reference/wear-os/wff/common/attributes/source-type)
- [系统数据来源 SUNRISE_SUNSET](https://developer.android.com/reference/androidx/wear/watchface/complications/SystemDataSources)
- [DefaultProviderPolicy](https://developer.android.com/reference/wear-os/wff/complication/default-provider-policy)
- [组件类型与数据](https://developer.android.com/reference/wear-os/wff/complication/complication)
- [Localization 的范围](https://developer.android.com/reference/wear-os/wff/common/localization)
