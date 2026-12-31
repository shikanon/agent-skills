---
name: ui-ux-pro-max
description: "为网页、移动端和桌面应用设计或评审界面。检索风格、配色、字体、图表、交互和技术栈建议，生成设计系统、页面规范、CSS 或 DTCG 令牌与本地预览。"
license: MIT
compatibility: "Python 3.9+，仅使用标准库。查阅参考文档无需终端。"
metadata:
  version: "1.0.0"
  script-layout: directory
  upstream: "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6"
---
# UI/UX Pro Max

先确定用户要完成的动作、产品类型、平台和技术栈。已有界面先检查项目组件和设计令牌，保留品牌、交互约定与用户指定的风格。评审任务先列出有证据的问题、影响和复验方法，用户只要求评审时不改代码。

## 在 LightMao 中使用

通过 read_skill_resource 获取此页。将以下命令中的 SEARCH 换成回执里的 scriptPaths["scripts/search.py"] 绝对路径，保持引号。在项目目录运行。Windows 可用 py -3。无需联网或全局安装。无终端时按需读取 references/quick-reference.md 和 references/pro-rules.md，说明尚未实跑的部分。长文按 nextOffset 翻页。完整英文流程和命令选项见 references/upstream.md，其中相对路径按本页说明替换。

1. 用简短英文关键词描述产品、受众、核心场景与风格，先生成一套候选方案。例如教育平台教师端要一眼看见待批任务和学生进度：

       python3 -B "SEARCH" "education teacher dashboard analytics accessible" --design-system -p "Classroom" -f markdown

2. 针对主要风险分别查证。按需替换搜索词、领域或技术栈。零结果时换词重查，区分检索结果与自己的推断。

       python3 -B "SEARCH" "form error focus keyboard" --domain ux --json
       python3 -B "SEARCH" "trend comparison" --domain chart --json
       python3 -B "SEARCH" "accessible modal dialog" --stack react --json

3. 用户需要可复用的设计系统时，将 OUT 换成目标项目的绝对目录。先检查已有 MASTER.md 与页面覆盖规则，避免覆盖人工修改。按需使用 --tokens dtcg 导出 JSON 或 --tokens css 导出变量。只需建议时省略 --persist。令牌是项目级资源。

       python3 -B "SEARCH" "education teacher dashboard analytics accessible" --design-system -p "Classroom" --persist --output-dir "OUT" --page dashboard --tokens css --preview --lang zh-Hans

4. 将结果落实到任务主流程和实际组件，说明关键取舍。核对文字对比度、触控目标、键盘焦点、错误恢复、加载与空状态、长文案、深浅模式及减少动效偏好。在可用浏览器中检查窄屏、桌面与键盘操作。交付时列出路径、实测结果及未验证项。自动生成的预览展示的是设计系统，正式页面需单独验证。

数据和脚本按上游 2.15.0 的 ui-ux-pro-max 主技能打包，来源、许可见 [上游代码](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/src/ui-ux-pro-max) 和 LICENSE。字体与图标库提供元数据，使用具体资源前核对其授权。
