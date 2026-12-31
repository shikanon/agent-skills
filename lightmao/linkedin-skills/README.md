# LinkedIn Skills for LightMao

本包基于 [Sergey Bulaev 的 linkedin-skills v1.1.33](https://github.com/sergebulaev/linkedin-skills/tree/690673a8f3a35af334ce5b816dce40d533bad9fe)，遵循 [MIT 许可](LICENSE)。LightMao 版本为 1.0.0。保留 12 个子流程、通用参考资料、作者资料模板、Python 库和审核脚本。新增中文入口与仅做本地预览的命令。隔离项目配置，取消对相邻插件目录的作者资料查找。省略其他客户端插件文件、上游开发测试工具与独立发帖命令，已获授权的操作仍可通过原库完成。

## 无需账号的工作

把原帖、评论树、主页资料或一段口述交给 LightMao 即可。撰稿、润色和规划不需要 API。Python 3.9+ 的标准库即可运行预览、作者资料和文字统计脚本。没有脚本路径时使用文字流程。包内脚本只读，用户文件保存在项目中。

## 可选服务

仅在任务需要、用户同意使用相应服务时配置。将 scripts/linkedin.py 的绝对路径向上取两级得到包根目录，原文中的 $B 代表此路径。使用项目虚拟环境执行 `python -m pip install -r "$B/requirements.txt"`。优先沿用用户授权的环境变量，也可在当前工作目录使用未提交的 .env。不要把凭据放入技能目录。运行 `python -B "$B/scripts/check_config.py" --offline` 只检查配置，不证实服务连通。

| 用途 | 配置 | 无配置时 |
| --- | --- | --- |
| Apify 获取公开内容 | APIFY_TOKEN | 让用户提供内容或导出记录 |
| Publora 发布或排期 | PUBLORA_API_KEY 和 LINKEDIN_PLATFORM_ID | 给出目标链接和可复制的草稿 |
| Pixfaro 配图 | PIXFARO_TOKEN | 给出配图构思或提示词 |
| 检测工具 | 参考 skills/linkedin-humanizer/scripts/detectors.env.example，通过环境变量提供 | 本地 --demo 仅为示例数据，不能作为实际评分 |

外部服务可能收费。使用前说明发送哪些内容、发送给谁和预计费用。不要将私人材料交给未经授权的服务。上游子流程中提到的 Claude 专属路径、密钥存放方式、宣传和账号连接建议均以本包的 SKILL.md 为准。作者资料和服务凭据由用户管理，卸载技能后仍保留。

仅在获得最终确认后，按照 [操作约定](references/operating-rules.md) 使用原库。检查当前服务和账号，未经许可不要启用自定义发布程序。发布函数不代为核实用户授权。若目标是嵌套回复，先从评论树确认顶层父评论。解析 URL 只提取标识，不证明目标存在或账号有权操作。

## Apify 数据来源

下表列出当前版本实际调用的公开内容读取器。费用和可用性以调用时的服务信息为准。

| Use case | Actor |
| --- | --- |
| 帖子详情 | `apimaestro/linkedin-post-detail` |
| 评论与回复 | `apimaestro/linkedin-post-comments-replies-engagements-scraper-no-cookies` |
| 用户近期评论 | `apimaestro/linkedin-profile-comments` |
| 点赞和评论名单 | `scraping_solutions/linkedin-posts-engagers-likers-and-commenters-no-cookies` |
