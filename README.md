# YoRHa Expedition Weather 1.3.1

用于 Wear OS 的 YoRHa 风格表盘，采用 Watch Face Format（WFF）3。显示时间、日期、电量、天气、心率、步数，以及底部的 **SUNRISE / SUNSET** 和 **FEELS LIKE**。表盘固定文字和单位均为英文；没有读数时显示占位，不填入虚构数据。

- 应用名：**YoRHa Expedition Weather**
- 包名：`com.yorha.expedition.weather`
- 版本：`1.3.1`，`versionCode 14`
- 最低系统：API 35 / Wear OS 5.1
- 安装包：[下载 APK](dist/YoRHa_Expedition_Weather_1.3.1_debug.apk?raw=true)

## 预览

| 正常显示 | AOD 息屏显示 |
|---|---|
| ![正常布局](previews/YoRHa_Active_Layout.png) | ![AOD 布局](previews/YoRHa_AOD_Layout.png) |

预览由工程 XML 和真实字库生成，不是实机截图。预览时间为示意，其他读数使用占位。AOD 只保留黑底时间和日期。

## 安装到手表

只需要上面的一个 APK，不依赖 YoRHa Data。

1. 下载 APK 并传到手机。
2. 在已连接手表的 GeminiMan WearOS Manager 中，选择 **Applications → Install APK**，把 APK 安装到手表。
3. 首次安装时，在手表长按表盘，选择 **YoRHa Expedition Weather**。
4. 进入表盘编辑 → 数据组件 → **19 · Feels like**，选择天气应用提供的“体感温度”来源。这一步只需配置一次。

**从 Weather 1.3 更新：直接覆盖安装，不要先卸载。** 仓库中的 APK 沿用原包名、签名和组件编号，已有数据来源设置应保留。它可以与旧版 1.2 同时安装。

若电脑已完成 ADB 配对，也可运行：

```bash
bash ./tools/install.sh 手表IP:连接端口
```

这里填写无线调试的连接端口，不是配对端口。

## 数据从哪里来

| 组件 | 来源及显示方式 |
|---|---|
| 时间、日期、电量 | 系统字段；日期固定英文 |
| WEATHER | 系统天气，显示温度、图标及当天高低温 |
| HEART RATE | 默认系统心率来源，单位 `bpm` |
| STEPS | 默认系统步数来源，单位 `steps` |
| SUNRISE / SUNSET | 默认系统来源，**一个格子、一个图标、一个时间**，显示下一次日出或日落 |
| FEELS LIKE | 从用户所选天气来源取得体感温度文字 |

体感温度需要手动选择一次来源；WFF 没有本工程可直接调用的原生体感字段或公开默认来源编号。数值按系统或提供方的刷新节奏更新，并非每秒测量。

温度文字可能已经包含 `°`、`°C` 或 `°F`，本版不重复追加单位。底部两个组件隐藏提供方标题，固定英文标签和字体由表盘控制；来源返回的数值格式仍跟随来源。

没有数据时显示 `--:--` 或 `--°`。先确认手表天气应用能显示相应数据，并检查定位和权限。详细说明见 [数据接口与限制](docs/DATA_INTEGRATION.md)。

## 1.3.1 修改

将 **FEELS LIKE** 数值向左移动 8、向上移动 4 个表盘逻辑像素，让数字靠近温度计并与图标对齐。字号、单位、数据来源和其他布局保持不变。

用户已反馈本次调整可用。构建、Android Lint、官方 WFF 3 与内存检查、APK 签名和对齐检查均已通过；Lint 为 0 个错误、8 个已说明的警告。没有进行完整的设备刷新、续航或长期 AOD 测试。具体结果见 [验证说明](docs/VALIDATION.md)。

## 从源码构建

需要 JDK 17、Python 3、Android SDK Platform 35 和 Build Tools 35.0.0。工程附带 Gradle 8.9 wrapper，使用 AGP 8.7.3。

```bash
export JAVA_HOME="你的JDK17目录"
export PATH="$JAVA_HOME/bin:$PATH"
export ANDROID_HOME="你的Android SDK目录"
chmod +x gradlew tools/*.sh
./tools/build.sh
```

网页上传或 ZIP 下载可能不保留脚本执行权限，上面的 `chmod` 用于恢复权限。

也可以在本地 `local.properties` 中设置 `sdk.dir`。脚本生成表盘 XML，执行 APK 构建、Lint、官方格式与内存检查，再把 APK 放到 `dist/`。

仓库不包含签名密钥、本机路径配置或构建缓存。首次自行构建会在本地生成新的调试签名，**因此自行构建的 APK 不能直接覆盖仓库原签名 APK**。需要延续原安装的用户请使用仓库提供的 APK；原签名密钥由项目持有人在本地保存。

重新生成布局预览需要 `fonttools==4.60.2`：

```bash
python3 tools/generate_watchface.py
python3 tools/layout_preview.py
# macOS 可将 SVG 转为 PNG
qlmanage -t -s 960 -o previews previews/layout-active.svg previews/layout-ambient.svg
```

常规 APK 构建不需要 fonttools。SVG 已内嵌背景和字形，也可以直接打开查看。

## 主要文件

| 文件 | 用途 |
|---|---|
| [watchface.xml](app/src/main/res/raw/watchface.xml) | WFF 表盘源码 |
| [generate_watchface.py](tools/generate_watchface.py) | 布局生成脚本，修改布局从这里开始 |
| [DESIGN_CHANGES.md](docs/DESIGN_CHANGES.md) | 设计与字体说明 |
| [DATA_INTEGRATION.md](docs/DATA_INTEGRATION.md) | 数据来源及不支持的接口 |
| [COMPATIBILITY_AND_AUDIT.md](docs/COMPATIBILITY_AND_AUDIT.md) | 格式、兼容性及官方资料 |
| [VALIDATION.md](docs/VALIDATION.md) | 已完成的验证与限制 |
| [previews/](previews/) | 正常及 AOD 布局预览 |
| [dist/](dist/) | 可安装 APK |

主时间使用 Orbitron 600，心率和步数使用 Rajdhani SemiBold，日期、天气、标签及装饰使用 Zen Kaku Gothic New Medium。

## 素材与许可

这是个人表盘项目。代码、背景角色素材、字体和官方工具不能视为采用同一许可证；本仓库没有为全部内容统一授予开源许可。

字体许可分别见 [Orbitron](assets/fonts/Orbitron-OFL.txt)、[Rajdhani](assets/Rajdhani-OFL.txt) 和 [Zen Kaku Gothic New](assets/fonts/ZenKakuGothicNew-OFL.txt)。官方验证工具保留 [Apache 2.0 许可](tools/official/LICENSE.txt) 和 [来源说明](tools/official/PROVENANCE.md)。背景处理方式见 [IMAGEGEN.md](assets/IMAGEGEN.md)。
