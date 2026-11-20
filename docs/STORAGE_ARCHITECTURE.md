# Research Craft Lab · 长期可扩容存储方案 v1.0

更新：2026-11-20。**存储架构与科研证据管理是两个不同问题**：原始文件可保存，不代表可从中自动获得可信知识；Markdown 提炼后也不能默认代替原稿。

## 1. 目标

- 使用 GitHub **私有仓库**维护可编辑知识、研究记录、论文与基金草稿、代码与版本；保持普通 Git 历史轻量。
- 使用单一资产目录（文件 ID + SHA-256 + 权限 + 存储位置）关联云端、私有本地存储和原始资料；SHA-256 相同时不重复上传。
- 接受未来增加的新对象存储服务，不将程序写死到某一个云厂商。
- 避免重复压缩、机械 OCR 和版权不明资料的外部传播。
- 至少有两个**独立故障域**的副本才能称为备份；同步镜像不是不可变备份。

## 2. 存储层（建议预算和权限由用户单独配置）

| 层 | 技术 | 实际用途 | 状态 |
| --- | --- | --- | --- |
| Core | GitHub 私有普通 Git | Markdown/QMD、代码、数学推导、研究卡、基金与论文分析、许可安全的少量图片 | 已建立 |
| Frequent | 现有 Google Drive | 授权取得的个人文献、研究附件、阶段导出 | 已建目录，实际配额须用户查验 |
| Versioned binary | Git LFS | **经授权**需跟踪二进制版本的大型科研资产；不是通用无限备份 | 可选，尚未开启 |
| Object tier A | Cloudflare R2 | 按需扩展授权原始资料/冷资料；通过 S3 API/rclone 对接 | 候选，用户尚未连接 |
| Object tier B | Backblaze B2 | 可作为另一个独立备份目的地，注意真实计费 | 候选，用户尚未连接 |
| Offline | 本地资料盘 / 移动硬盘 / NAS | 最重要原件和授权备份 | 用户自行准备/授权 |

不要为了累积免费额度无限注册云账号。容量并不能由拆文件名获得。按实际体量和预算增加供应商；凭据存在本地凭据存储，不进入 Git。

## 3. GitHub 限制与分卷原则

- 常规 Git：文件超过 50 MiB 警告，超过 100 MiB 拒绝；仓库应尽量保持小，避免大型原件进入历史。
- 在 GitHub Web 界面上传的文件有更小的单文件限制；**拆为多个 48 MiB 文件不减少总体积，也无法消除历史膨胀**。
- Git LFS 是管理经授权大型二进制的更好选项；其免费额度和费用依实际 GitHub 账户查看。
- `scripts/pdf_archive.py` 的 `--mode pages` 创建独立可读的分卷 PDF，每卷默认小于 48 MiB；但重组后**不能保证字节相同**，交互对象/书签可能受影响。
- `--mode bytes` 创建精确的二进制分片并支持 SHA-256 无损还原；分片自身**不是有效 PDF**。
- 分卷输出目录只能位于本地受控资料目录，默认不进入 GitHub。只有具有版权/权限且确实需要分发的资产才考虑专门的二进制渠道。

## 4. 单一来源身份（文件不必每处都复制）

每个资产登记：`source_id / canonical title / edition/version / sha256 / size / rights / storage backend / opaque storage ID / access / reading_scope / checked_on`。存储位置不等于完整来源：教材要有 DOI/ISBN/版本、章节范围，论文要有原文页面位置。

**副本策略：**
- `source of truth`：有权持有的原件，保留一个主副本。
- `backup A`：另一个独立位置的加密/受控备份（按权限）。
- `working extract`：按需提取的页段和可编辑资料，本地生成、使用后可丢弃。
- `research knowledge`：原创摘要、定理推导、实验记录，存 Git 并由版本历史保存。

`archive_assets.py scan` 用 SHA-256 查真正相同的文件；**不同版本**即使同名也不能自动删除。

## 5. 扩容规则（以实际余额为准）

- 普通 Git 保持轻量（目标数百 MiB 以内，非硬上限）。
- 单个来源大于 20 MiB 或权利不清：默认只登记来源 ID/元数据，使用 Drive/本地/受控对象存储；不提交二进制。
- 经授权且需要 Git 版本跟踪的二进制，考虑 Git LFS。
- Drive 剩余空间趋紧时，优先清理**可验证的完全重复**资料；之后按权限、价格选 R2/B2 或独立存储盘，不能隐瞒可能发生的持续费用。
- 对重要原件做至少两份独立副本并定期 SHA-256 校验；对私有研究申请和患者资料遵守机构、伦理和合同限制，不使用未经批准的公有云。
- 原始论文 PDF、教材图片和整章转录不应因仓库 Private 就自动视为可以公开或分发。

## 6. 与 ChatGPT 和 Codex 对接

- ChatGPT 网页版负责研究问题、原文要点审查、知识结构与论文/基金论证；不得假设能自动访问用户本地硬盘。
- 本地 Codex 按文件注册表定位允许访问的目录，**仅提取当前专题的章节**。不能把大量扫描件和版权材料复制到 Git。
- 文献卡只保存从本人核读产生的原创研究分析，以及对原文页/式/图的引用；PDF 自动提取的原文存 `local/`（已被 `.gitignore` 忽略）。
- 详细处理见 [书籍提炼协议](BOOK_DISTILLATION.md) 和 [本地工具说明](../storage/README.md)。

## 7. 可核验的公开来源（2026-11-20 核查）

- GitHub 大文件规则：https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
- Git LFS 配额：https://docs.github.com/en/billing/concepts/product-billing/git-lfs
- Cloudflare R2：https://developers.cloudflare.com/r2/pricing/
- Backblaze B2：https://www.backblaze.com/cloud-storage/pricing
- Google Drive：https://support.google.com/accounts/answer/9312312
- PyMuPDF Markdown 提取：https://pymupdf.readthedocs.io/en/latest/pymupdf4llm/api.html