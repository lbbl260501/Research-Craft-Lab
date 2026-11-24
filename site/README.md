# Quarto 阅读入口

这是轻量骨架，内容以仓库规范与研究资产为主；**当前不自动发布网站，也不代表GitHub Pages已启用**。

正式课程默认保存在 `problems/**/*.md`，通过GitHub文件页直接阅读和渲染（包括GitHub支持的数学公式）。聊天用于答疑和批改。Quarto网站仅作为未来可选的统一导航层，不与GitHub Markdown文件页混为一谈。

仓库目前为私有仓库。不得为课程展示而擅自启用可能公开访问的GitHub Pages；需先明确公开范围并检查内容权限。

安装 Quarto 后，在仓库根目录运行：

```powershell
quarto preview site
quarto render site
```

输出到 `site/_site/`，已被 Git 忽略。当前只渲染阅读入口，正式文章另按其来源路径编译和审核。实际渲染是否完成见 [验收记录](../docs/SETUP_REPORT.md)。
