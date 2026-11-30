---
title: 快速上手
keywords: MaixSense, D640, 快速上手, 在线预览, MaixSense Tool, 深度相机, udev
update_open: false
update:
  - date: 2026-10-27
    version: v0.1
    author: lxowalle
    content: 初版
---

## 准备设备

准备好设备、一根 USB 2.0 Type-C 数据线和一台带浏览器的电脑。

## 连接设备

1. 将设备通过 USB 线连接到电脑。
2. 等待设备启动，正面的红外灯亮起时说明设备已启动。

## Linux 访问权限

Linux 用户首次连接时，先完成本节设置。Windows 和 macOS 用户可继续查看“打开在线预览”。权限配置适用于网页预览、上位机、SDK 和 ROS2，不需要为每个工具分别配置。

### 配置设备访问规则

```bash
# 允许当前桌面会话和 video 组访问设备的 USB、视频接口
sudo tee /etc/udev/rules.d/99-maixsense-d640.rules >/dev/null <<'EOF'
SUBSYSTEM=="usb", ATTR{idVendor}=="359f", ATTR{idProduct}=="4301", GROUP="video", MODE="0660", TAG+="uaccess"
SUBSYSTEM=="video4linux", ATTRS{idVendor}=="359f", ATTRS{idProduct}=="4301", GROUP="video", MODE="0660", TAG+="uaccess"
EOF
# 重新加载并应用规则
sudo udevadm control --reload-rules
sudo udevadm trigger
```

执行后重新插拔设备。

### 查询和配置用户分组

通过终端或 SSH 使用设备时，检查当前用户是否属于 video 组：

```bash
# 查询当前会话所属的用户组
id -nG
```

如果输出中没有 video，执行：

```bash
# 将当前用户加入 video 组
sudo usermod -aG video "$USER"
```

退出并重新登录，让分组设置生效。SSH 用户需要断开连接后重新登录。随后再次执行 id -nG，确认输出包含 video。

### 检查权限是否生效

```bash
# 再次确认当前会话包含 video 组
id -nG
# 查看视频节点的所属组和访问权限，可能同时包含电脑自带的摄像头
find /dev -maxdepth 1 -name 'video*' -exec ls -l {} +
```

设备的视频节点应允许 video 组读写，权限通常显示为 crw-rw----，带访问控制列表时可能显示一个加号。只看到设备名称不代表已有访问权限，还要确认当前会话分组已更新。

如果没有视频节点，先检查数据线、USB 连接和设备启动状态。完成后重新打开网页预览或采集工具。浏览器仍会单独询问是否允许访问摄像头，按后面的步骤授权即可。

## 打开在线预览

第一次使用时，选 **UVC** 就能查看画面。想测距、看点云或管理设备时，选择 **NCM**（通过 USB 线建立的网络连接）。

1. 用 USB 数据线将相机接到电脑，打开 [在线预览](https://maixsense.sipeed.com/d640/)。
2. 在页面顶部选择连接方式。选 **UVC** 时，按浏览器提示允许访问摄像头。选 **NCM** 时，确认电脑已识别相机的 USB 网络连接。
3. 在左上角选择设备名，例如 `MSDxxxxxxx`。看到 **正在预览** 后，继续选择画面。

![浏览器请求相机访问权限](../../../assets/maixsense/maixsense-d640/ms-d640-web-connect.jpg)

| 模式 | 可用功能 |
| --- | --- |
| UVC | 通过浏览器的摄像头接口查看设备提供的伪彩深度和红外画面。 |
| NCM | 通过 USB 网络读取原始深度，使用点云、伪彩范围调节、MCAP 录制和设备管理。 |

## 选择画面

1. 点击顶部的 **实时预览**。
2. 勾选 **伪彩深度**、**原始深度**、**左红外**或**右红外**。可以同时查看深度图和红外图。深度画面一次只显示一种：**伪彩深度**用颜色区分远近，**原始深度**用灰度显示。

![实时画面中的伪彩深度](../../../assets/maixsense/maixsense-d640/ms-d640-web-depth.jpg)

### 框选区域测距

1. 切换到 **NCM**，打开 **伪彩深度**或**原始深度**。
2. 在深度画面上按住鼠标左键，拖出一个框，圈住要测量的区域。
3. 在画面右下角读取平均距离，单位为毫米（mm）。如果框内没有有效深度，结果显示为 **—**。

![实时画面中的左红外灰度图](../../../assets/maixsense/maixsense-d640/ms-d640-web-left-ir.jpg)

## 查看和导出点云

1. 切换到 **NCM**，选择相机并确认设备在线。
2. 点击 **点云**。相机前方有有效深度时，页面会显示实时三维点云。
3. 用鼠标左键拖动旋转视角，滚轮缩放。点击工具栏的下载图标可导出当前点云为 PLY 文件。

![使用 NCM 实时查看点云](../../../assets/maixsense/maixsense-d640/ms-d640-web-point-cloud.jpg)

## 抓图与录制

抓图时，点击工具栏的相机图标，保存 PNG 图片。需要录制时，点击圆点图标并选择格式，录完后点击停止并保存文件。

| 格式 | 用途 |
| --- | --- |
| MP4 | 保存当前主画面，便于回看和分享，需要浏览器支持 MP4 录制。 |
| MCAP | 在 NCM 模式下录制同步红外图像和 IMU 数据，可供视觉惯性里程计（VIO）工具回放。 |

![录制菜单中的 MP4 和 MCAP 选项](../../../assets/maixsense/maixsense-d640/ms-d640-web-record.jpg)

## 调整画面与曝光

### 设置伪彩的近端和远端

在 **NCM** 模式下选择 **伪彩深度**，再打开工具栏的颜色映射范围设置。先用自动范围。想让颜色集中显示某一段距离时，关闭自动范围，按毫米填写近端和远端，再观察画面颜色如何变化。

![伪彩映射范围的自动开关和近远端设置](../../../assets/maixsense/maixsense-d640/ms-d640-web-setting-color-mapping-range.jpg)

### 缩放或旋转画面

点击工具栏的放大镜图标，用 **缩放**调节画面大小，用 **旋转**调整显示方向。

![画面缩放比例和旋转角度设置](../../../assets/maixsense/maixsense-d640/ms-d640-web-setting-zoom-rotation.jpg)

### 调整曝光与增益

先保持自动曝光。画面太暗或太亮时，打开 **曝光与增益**面板，关闭自动曝光，再小幅调整曝光时间或增益，观察红外画面的亮度。设置会同时应用到左右相机。

![曝光与增益面板](../../../assets/maixsense/maixsense-d640/ms-d640-web-setting-exposure.jpg)

## 管理模型与固件

连接 NCM 后，点击顶部的立方体图标打开 **设备管理**。

### 上传或切换深度模型

1. 打开 **模型** 标签，查看设备存储、模型尺寸和当前启用的模型。
2. 点击 **上传 ZIP** 并选择适用于 D640 的模型包。
3. 在目标模型旁点击 **切换**，等该模型标记为 **正在使用** 后再查看深度画面。

![设备管理中的模型列表和上传入口](../../../assets/maixsense/maixsense-d640/ms-d640-web-update-model.jpg)

### 更新固件

1. 打开 **固件管理** 标签，查看当前版本。
2. 点击 **更新固件**，选择适用于 D640 网页更新的 ZIP 固件包并确认。
3. 更新期间保持供电和 USB 连接。设备会短暂断开，等待它重新上线后，在 **固件管理** 中核对版本。

![设备管理中的固件更新入口](../../../assets/maixsense/maixsense-d640/ms-d640-web-update-firmware.jpg)

## 下一步

- 测距、点云、抓图与固件更新：[上位机软件指南](./gui.md)
- 在自己的程序里读取数据：[SDK 开发指南](./sdk.md)
- 连接或画面异常：[常见问题](./faq.md)
