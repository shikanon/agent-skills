# 查询范围

默认查询本机 music-dl 的网易云、QQ、酷我曲目元数据。缺少该可选程序、临时服务无法启动或所有来源无结果时，默认关键词搜索会尝试 Apple 公开目录，并保留原错误。Apple 默认使用香港目录，可用 --country 指定两位地区代码。可用 --sources 指定逗号分隔的 netease,qq,kuwo,kugou,migu,apple，指定后不会静默换来源。每个来源默认返回前三条，--limit 可设 1 到 20。搜索顺序不代表榜单名次。

使用 charts --sources qq 查看榜单，再以 hot --sources qq --chart-id "榜单ID" 查询该榜。榜单依赖兼容的 music-dl，不需要个人 Cookie。关键词和榜单都只处理元数据。来源状态 EMPTY_OR_UNAVAILABLE 表示无法区分平台异常和未命中。部分成功时按来源列明，不拼接为全网排名。

本地查找需要 ffprobe，交付还需要 FFmpeg。优先使用环境变量 FFPROBE 和 FFMPEG，其次是 PATH 和用户已有的 go-music-dl 媒体工具配置。只读取指定的可信曲库，单文件也可以作为 library 输入。未标注曲名或歌手的文件不自动匹配。目标文件名扩展名要与源文件一致。
