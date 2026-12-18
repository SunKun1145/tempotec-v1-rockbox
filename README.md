# TempoTec Variations V1 — Rockbox（移植中）

> ⚠️ **早期实验，尚未可用。** 目前没有可运行的构建。

## 这是什么

把 [Rockbox](https://www.rockbox.org/) 移植到 TempoTec Variations V1 的项目。

Rockbox 官方目前只有 HiBy R1（480×800）和 HiBy R3 Pro II（480×720）的
**Hosted** 端口——Rockbox 跑在原厂 Linux 之上，不替换 bootloader。
V1 与它们同为 Ingenic X1600 + HiBy Linux，所以移植是可行的。

## 为什么是 Hosted

- 不用动 bootloader，失败随时回原厂
- V1 的屏幕、触摸、DAC、按键都需要单独适配
- 本仓库只放 **V1 的 target 代码和构建脚本**，不复制 Rockbox 源码；
  构建时从 Rockbox 上游拉取源码并打上补丁

## 与 R1 的差异（需要适配）

| 项目 | HiBy R1 | TempoTec V1 |
|---|---|---|
| 屏幕 | 480×800 | 240×320 |
| SD 挂载点 | `/data/mnt/sd_0` | `/mnt/sd_0` |
| 触摸 | hyn_ts | cst8xx_touch |
| 电池/PMU | — | HBC3000 / AXP2101 / CW2015 |
| 按键 | 音量+/-、播放、下一首、电源 | 相同键码（115/114/164/163） |

## 计划

1. 新增 `hibyv1` hosted target（配置、按键、触摸、电量、LED）
2. 用 Rockbox 的 `mipsel-rockbox-linux-gnu` 工具链编译
3. 通过 [tempotec-v1-multiboot](https://github.com/SunKun1145/tempotec-v1-multiboot)
   的启动钩子从 SD 卡启动（不刷机）

## 已知限制（预期）

- Rockbox 没有蓝牙 / Wi-Fi / USB DAC（R1 端口也是如此）
- 240×320 的主题需要适配
- 触摸、音量控制、电量显示都要逐个验证

## 许可

GPL-2.0-or-later（与 Rockbox 一致）。Rockbox 及其代码归 Rockbox 项目所有。

## 致谢

- [Rockbox](https://www.rockbox.org/)
- HiBy R1 / R3 Pro II hosted 端口的作者们
- [HibyPort wiki](https://www.rockbox.org/wiki/HibyPort)

## 构建

仓库里是 V1 的移植补丁（`port/`）和 GitHub Actions 工作流。工作流会：

1. 拉取 Rockbox 源码
2. 打上 V1 补丁
3. 构建 `mipsel-rockbox-linux-gnu` 工具链（首次约 20-40 分钟，之后走缓存）
4. 编译 `hibyv1` 目标并上传产物

在 Actions 里手动触发 `Build hibyv1` 即可。
