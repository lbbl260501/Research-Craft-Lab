# Storage toolkit (local processing only)

本目录只存储技术配置和来源索引，不存原书 PDF、医学影像、保密基金材料或凭据。

## 安装

```bash
python -m pip install pymupdf  # 只在 PDF page-split / notes 时需要
```

## 1. 检查已有资料和重复上传

```bash
python scripts/archive_assets.py scan '/path/to/research_library'
python scripts/archive_assets.py register '/path/to/book.pdf' \
  --id B-0001 --title 'Book title, edition' --rights unverified \
  --tier local-only --catalog local/archive-assets.jsonl
```

同 SHA-256 的原始文件不会登记成新副本。`local/` 被 Git 忽略，包含文件名的私有目录不得不经审核提交。

## 2. 分卷与校验（不是 GitHub 免额度技巧）

**可阅读分卷：**

```bash
python scripts/pdf_archive.py split '/path/to/authorized.pdf' \
  --mode pages --max-mib 48 --out-dir local/volumes/my_book
python scripts/pdf_archive.py verify local/volumes/my_book/manifest.json
python scripts/pdf_archive.py join local/volumes/my_book/manifest.json \
  --output local/rejoined.pdf
```

这种模式按 PDF 页面拆分，适合传输或分阶段人工阅读，合并后的 PDF 不保证原始字节一致；高级表单、书签、附件应单独验证。

**字节无损分片：**

```bash
python scripts/pdf_archive.py split '/path/to/authorized.pdf' \
  --mode bytes --max-mib 48 --out-dir local/fragments/archive1
python scripts/pdf_archive.py verify local/fragments/archive1/manifest.json
python scripts/pdf_archive.py join local/fragments/archive1/manifest.json \
  --output local/restored.pdf
```

这里每份 `.bin` 不是 PDF，但可按 SHA-256 无损拼回原始文件。以上操作都不会调用网络，也不会将大文件自动提交 Git。

## 3. PDF 质量检测与局部文字提取

```bash
python scripts/pdf_notes.py probe '/path/to/book.pdf'
python scripts/pdf_notes.py extract '/path/to/book.pdf' \
  --pages 12-18 --out local/extracted/book-p12-p18.md
```

抽取是**尚未校核的原文**，保留本地不提交。校对后依据 `docs/BOOK_DISTILLATION.md` 和 `templates/book_knowledge_note.md` 创建新的原创知识文章。

## 4. 新的远程存储

在 `providers.example.json` 中预留 Git LFS、Cloudflare R2、Backblaze B2 选项。它们仍需用户自行注册或授权并按需支付费用；当前仅 Github/Drive 已经有真实位置。不得在代码或 Git 中填写密钥。