---
name: agent-sprite-forge
description: 制作和检查 2D 游戏精灵图、透明动画和地图，支持媒体路由诊断、视频抠像、逐帧对齐、像素绘制、碰撞与跳跃可达性检查和引擎导出。
license: MIT
compatibility: 需要 Python 3.10+、NumPy、Pillow 和 SciPy。视频编解码另需 FFmpeg 和 FFprobe。在线生成取决于用户授权的提供商和额度。
metadata:
  version: '1.0.0'
  script-layout: directory
  upstream: 'https://github.com/0x0funky/agent-sprite-forge/tree/b04eff2879d7197150dc0cc62ced638d3f0ddeb8'
  upstream-version: '1.2.1'
---

# Agent Sprite Forge

从 read_skill_resource 的首屏结果取 scriptPaths["scripts/forge.py"]。
下文用 `$forge` 代表这个绝对路径。在项目目录调用，路径按当前终端语法引用。无全部权限终端时可依据参考文件给出制作规格和验收方案，明确哪些资产尚未生成。

## 先确认交付目标

复用已有母版、地图、动作视频和项目约定。明确镜头方向、游戏内尺寸、帧率、锚点、目标引擎和导出格式。保留原件和已有版本，用全新输出目录。只做检查时直接选对应工具，避免重生成。

优先复用 Python 3.10+ 环境，缺依赖时在项目虚拟环境按 requirements.txt 安装。SVG 栅格化另见 requirements-codeart.txt。视频编解码要求 ffmpeg 5.1+ 和 ffprobe 在 PATH 中。部分预览需要 Node.js 或浏览器。安装技能本身不安装这些依赖。

```sh
python "$forge" list
python "$forge" run generate2dmedia forge_doctor --no-exec --host-tools none --save doctor.json
python "$forge" run generate2dmedia route_media resolve --kind image
```

将 none 换成实际可用的媒体工具名。最后一条只解析路由，可改成 `--kind video`。退出码 3 表示没有对应生成通道，仍可处理现有素材。

## 按任务选工具

用 read_skill_resource 读取对应上游原文，按 nextOffset 翻页。原文关于密钥即授权、默认付费、宿主工具和安装路径的约定不适用于 LightMao。以本轮授权、实际可用工具和本页调用方式为准。

| 任务 | 参考 | 执行和验收 |
| --- | --- | --- |
| 媒体生成及费用记录 | references/generate2dmedia.md | 先解析路由，再按授权生成或复用素材。保存每次调用的文件路径、费用估算和失败原因。 |
| 角色、道具、特效和图集 | references/generate2dsprite.md | 先统一母版和视角。切图前检查跨格、触边和缺帧，切图后检查脚底基线、动作相位及比例。按需导出 Aseprite 或 Godot 资源。 |
| 视频转透明序列 | references/video2dsprite.md | 排查边缘截断和背景色冲突，抠像后在深浅背景逐帧检查残色、空洞和抖动，固定画布及锚点，复核循环接缝或动作重音。打包后重新解码。 |
| 俯视或横版地图 | references/generate2dmap.md | 分开背景、碰撞、出生点和路径。按角色尺寸和跳距验证可达性，结合调试图检查碰撞是否贴合画面。按需导出 Tiled、Godot 或 LDtk。 |
| 代码绘制像素或矢量素材 | references/codeart2d.md | 用户指定代码绘制或没有生成通道且任务允许时使用。以 PixelSpec 定义图层和色板，运行严格检查，明确告知为代码绘制。 |

原文中的 `python <skill-dir>/scripts/工具.py 参数` 改为 `python "$forge" run 子技能 工具 参数`。先查 `--help` 确认参数。用 `list 子技能` 查看包内文件名，`read 子技能 references/文件名.md --offset 0` 分页读内部模板和示例。脚本返回的临时工具路径只在当次命令生效，后续继续用本入口。

```sh
python "$forge" run generate2dsprite sheet_qc spill --input icons.png --rows 1 --cols 2 --output-dir sheet-check
python "$forge" run video2dsprite video2dsprite process --video hover.mkv --output-dir keyed --frame-counts 12 --anchor center
python "$forge" run generate2dmap validate_layout --layout level.json --output-dir level-check
python "$forge" read codeart2d references/pixelspec.md
python "$forge" run codeart2d render_pixelspec --spec leaf.json --output-dir leaf --strict-qc
```

## 外部操作与回执

使用在线 API、委托其他 CLI、上传素材、消耗额度或修改持久设置前，核对用户对服务、素材、预算和动作的明确授权。存在密钥或已登录不代表同意。只有授权覆盖这一步时才在 `run` 后、子技能名前加 `--allow-generation`。不输出凭据，不把私有素材送往未经授权的服务。付费结果不明时先核对后台回执和账本。退出码 4 表示报告已写入但检查失败，明确指出原因和修正建议。

## 来源

[0x0funky/agent-sprite-forge 1.2.1](https://github.com/0x0funky/agent-sprite-forge/tree/b04eff2879d7197150dc0cc62ced638d3f0ddeb8) 的五个原始技能完整保存在 upstream/ 下的 ZIP 中。LightMao 新增本页、调用时校验解包的 Python 入口，另附上游原文以供检索。许可和第三方说明见 LICENSE 和 THIRD_PARTY_NOTICES.md。维护者在该提交的克隆目录中运行 `python references/rebuild.py 新目录` 可从 Git 对象重建全部上游文件并核对入口里的 DIGESTS。
