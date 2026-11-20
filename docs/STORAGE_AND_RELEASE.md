# 存储与发布

## 已连接位置

- GitHub：<https://github.com/lbbl260501/Research-Craft-Lab>（按用户要求使用 Private，初始化时核验）。
- Google Drive：[Research Craft Lab](https://drive.google.com/drive/folders/1eAOPJTUl-ywKUNHNTGHyNJDVqJMDOltp)。
- 原始来源：[01_Sources](https://drive.google.com/drive/folders/1d5db0Pm2zFGwVaBVXXlAtsjCfjvJ6khf)。
- 研究附件：[02_Research_Attachments](https://drive.google.com/drive/folders/1GP3F_kaPGwof-vH1fWsPBpXolu-Hdlu6)。
- 工程快照：[03_Release_Archives](https://drive.google.com/drive/folders/12RmoNkKebMDGecGjkiapWnnKRF9utE5y)。

## 分工

Git 保存可编辑文本、模板、源稿、必要代码与小型结果。Drive 保存有权使用的原始资料和大型附件；在 `literature/source_index.csv` 中登记文件 ID、链接、版本、访问范围与关联研究。

原始聊天副本放本地 `docs/imports/` 并被 Git 忽略。`local/`、数据、模型、凭据和构建产物也不进入普通提交。不要仅依赖后缀忽略规则判断材料适合共享。

研究数据按其实际授权环境存储；这里的 Drive 目录不自动代表可存放患者或合作方敏感数据。

## 同步和发布

Git 提交前运行检查并检查差异；同步前先读取远程状态，不强制覆盖。Drive 工程快照注明日期和来源版本，不作为 Git 冲突管理替代。

公开发布文章、网站或仓库时逐项审阅引用、原始资料许可、实验真实性和公开范围。网站默认只在本地预览；本次不建立自动部署。
