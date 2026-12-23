# 图片库

这是公开图床。上传前请检查截图里的账号、内部地址、客户资料和未公开设计。内部素材保留在受控存储中，不通过这里分享。

## 上传到哪里

在 PicGo 的 GitHub 图床中按用途选择配置。上传前确认仓库是 `WKing-dev/image_bed`，分支是 `main`。

| PicGo 配置 | 目录 | 用途 |
| --- | --- | --- |
| 日常截图（默认） | [temp/](temp/) | 可公开的临时截图，不自动清理 |
| 学习笔记 | [notes/](notes/) | 笔记插图 |
| 技术文档 | [docs/](docs/) | 教程、说明书和长期引用的图 |
| 项目 · STM32 | [projects/stm32/](projects/stm32/) | 开发文档插图 |
| 项目 · HTML-LVGL | [projects/html-lvgl/](projects/html-lvgl/) | 工具使用示例 |
| 项目 · 平板游戏 | [projects/lvgl/tablet-game/](projects/lvgl/tablet-game/) | 桌面和游戏截图 |
| R8.3 · 图片 / 图标 / 字体 / 截图 | [R8.3/](projects/lvgl/extracorporeal-ui/R8.3/) | 分别对应 images、icons、fonts、screenshots，仅限获准公开的预览 |
| my-github_picture | [img/](img/) | 历史图片，保留原路径 |

切换图床配置后，下一次上传前检查当前选项。临时截图也会公开；需要长期引用时，最好首次上传就选好目录。

## 命名与链接

- 日常截图用时间戳加主题，例如 `20261223-152010-menu.png`。项目预览沿用资源变量名，例如 `img_pump.png`。使用英文、数字、短横线或下划线。
- 同名不同图不要覆盖。新版本用新目录，同版本修订可加 `-v2`。这样旧文档仍能显示原图，也减少缓存带来的混淆。
- 在 Markdown 中使用 PicGo 返回的完整链接。下面的例子引用已有图片：

~~~markdown
![示例](https://cdn.jsdelivr.net/gh/WKing-dev/image_bed@main/img/typora-icon.png)
~~~

- 已被引用的文件不要随意改名、移动或删除。即使内容相同，不同路径也可能分别被引用。Git 历史不能保证旧的 main 链接一直有效。

## 检查重复图片

在仓库根目录执行 `python check_duplicates.py`（Python 3.10+，仅标准库）。扫描当前工作目录，包括刚放入但还没提交的图片。只列出字节完全相同的文件，不会自动删除，也不判断视觉上的相似度。检查远端最新内容前先同步本地副本。上传前可先把候选图片放到本地目录检查；若已存在，优先复用链接，不必重复上传。
