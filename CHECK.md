# ATELIER · 皮革包角双杆旅行箱 · 改题与复核

保持 `Detail` 为 2，把 `Rib_Count` 从 9 改到 13。前后两面筋条间距应从 42.5 mm 变为约 28.33 mm，首末中心距保持 340 mm。将 `Extension` 从 0.74 改到 0.35，握柄中心高度从 803.6 mm 降至 690.5 mm。恢复为 9 和 0.74 即可复位。

在 Windows x64、Blender 4.5.3 LTS 下，将交付工程和 `verify.py` 复制到空目录，关闭自动执行后重新打开。脚本只在当前进程里修改参数，逐项断言，最后复位，不保存工程。可在已将 Blender 加入 PATH 的终端中从工程目录执行。

以下第一行为实际命令，其余为脚本的标准输出。

```text
blender -b --factory-startup --disable-autoexec GT_23329.blend --python-exit-code 1 -P verify.py
PROJECT GT_23329.blend 4.5.3 LTS
SCENE 430 objects, 333 render-enabled meshes, 11 mesh materials incl. studio, 677 modifiers, 624 drivers
DEPENDENCIES external=0 actions=0 embedded_scripts=0
RIBS count=9 step=42.5000 span=340.0000 outer_edge=180.0000 limit=190.0000
RIBS count=13 step=28.3333 span=340.0000 outer_edge=180.0000 limit=190.0000
RIBS count=5 step=85.0000 span=340.0000 outer_edge=180.0000 limit=190.0000
RIBS count=15 step=24.2857 span=340.0000 outer_edge=180.0000 limit=190.0000
RIBS count=9 step=42.5000 span=340.0000 outer_edge=180.0000 limit=190.0000
TRAVEL Extension=0.74 grip_z=803.600
TRAVEL Extension=0.35 grip_z=690.500
TRAVEL Extension=0.00 grip_z=589.000
TRAVEL Extension=1.00 grip_z=879.000
TRAVEL Extension=0.74 grip_z=803.600
PORTS open=2 adjacent_wall=2
DETAIL render_enabled_geometry_objects [95, 255, 404]
PASS
```

对象数量按场景统计，包含灯光、相机和辅助对象。网格数按启用渲染的网格对象统计，材质数包含这些网格所用的棚景材质。驱动器数按物体上的驱动曲线统计。
