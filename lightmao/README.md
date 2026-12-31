# LightMao 官方技能市场

在 LightMao 技能市场按需安装。手动导入时请选择包含 SKILL.md 的单个技能目录，并保留其中的脚本和参考资料。

## 精选技能

在装有新版市场支持的 LightMao 中，打开「工具 → 技能 → 技能市场」搜「精选」。游戏素材工具请从游戏制作工作台进入「管理技能 → 技能市场」。安装默认停用，可在预览中勾选启用。调用脚本需要已开启的全部权限终端，安装不会执行脚本或配置第三方账号。

| 技能与上游 | 试用场景 | 依赖 |
| --- | --- | --- |
| [Horizon 资讯雷达](horizon/SKILL.md) · [来源](https://github.com/Thysrael/Horizon/tree/349342f194dffade897b2c4bb584ec83ec7ef4d3/skills/horizon) | 汇总近 24 小时的订阅，保留来源链接，再调整评分门槛并比较差异 | 运行另需 Horizon 2.1.0 项目和 Python 3.11.5+，实时处理依赖相应模型和信息源 |
| [Agent Sprite Forge](agent-sprite-forge/SKILL.md) · [来源](https://github.com/0x0funky/agent-sprite-forge/tree/b04eff2879d7197150dc0cc62ced638d3f0ddeb8) | 检查图集跨格、视频抠像和地图可达性，也可诊断生成通道或用代码绘制 | Python 3.10+ 和包内 requirements，视频另需 FFmpeg 与 FFprobe |
| [UI/UX Pro Max](ui-ux-pro-max/SKILL.md) · [来源](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6) | 给教育仪表盘生成设计系统、页面规范、CSS 变量和预览，检查 React 焦点管理 | Python 3.9+ 标准库，核心检索和导出可离线运行 |
| [LinkedIn 运营工具箱](linkedin-skills/SKILL.md) · [来源](https://github.com/sergebulaev/linkedin-skills/tree/690673a8f3a35af334ce5b816dce40d533bad9fe) | 12 个流程覆盖采访、写作、排期规划、主页优化、互动分析等，先预览再确认 | 草稿无需账号，本机预览用 Python 3.9+，外部服务独立授权 |

四个适配包均从 1.0.0 起，保留各自的 MIT 声明。安装目录可删除，用户保存在项目中的成果、作者资料和另外安装的运行环境独立保留。授权范围外不发送内容、不代为开通服务。

## 其他技能

| 技能 | 版本 | 用途 |
| --- | --- | --- |
| [去AI味](natural-writing/SKILL.md) | 1.0.0 | 写作、改稿和诊断，减少模板腔。给邮件、汇报、社媒文案、故事或口播稿去 AI 味，保留事实和作者口吻。 |
| [短视频脚本与分镜](short-video-storyboard/SKILL.md) | 1.0.0 | 为 3 分钟内的短视频拆解镜头。把选题、文案或口播稿写成七列分镜表，配上封面方案、拍摄清单与剪辑提示。 |
| [Music Search](music-search/SKILL.md) | 1.0.0 | 音乐搜索、热歌榜和版本比对。可从用户授权的本地曲库查找、核验并复制歌曲，报告每个来源的查询状态。 |
| [试玩观察记录](playtest-observation/SKILL.md) | 1.0.0 | 用可复现的观察记录整理试玩问题，区分直接证据、推测和待验证项。 |
| [玩法提案画布](game-feature-brief/SKILL.md) | 1.0.0 | 把一个玩法点子整理成可以快速制作和试玩验证的原型提案。 |
| [素材交付清单](asset-handoff-sheet/SKILL.md) | 1.0.0 | 为角色、特效和界面素材制作可供项目集成的命名、尺寸与验收清单。 |
| [界面状态梳理](interface-state-map/SKILL.md) | 1.0.0 | 用状态表梳理加载、空列表、失败与恢复，给出用户可验证的交互验收项。 |

Music Search 支持榜单查询、版本比对与用户授权的本地曲库文件复制。仓库根目录的同名技能独立维护。

## 发布约定

[catalog.json](catalog.json) 列出版本、文件列表、总字节数与包摘要。文件路径相对于各技能目录。更新技能时同步更新版本和清单，并在 LightMao 发布端核对摘要。仅修改 GitHub 文件不会让新代码自动获得信任。

精选技能另提供 [一次下载的发布包](bundles/)，内容为 gzip 压缩的 JSON，解压后包含 rootName 与按路径排序的 files。每个文件记录 path 与 base64，原文在各技能目录中。维护者在 LightMao 根目录运行 `node --import tsx scripts/sync-curated-skills.mjs ../agent-skills`，核对来源、许可、文件列表和摘要，同步发布两边的副本。提交技能仓库后，在 LightMao 的 `packages/skills/official-source.ts` 固定该提交。手动导入请使用单个技能目录。
