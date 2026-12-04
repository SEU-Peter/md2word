<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/cover-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/cover-light.svg">
  <img alt="md2Word — 从 Markdown，到公文。" src="docs/assets/cover-light.svg" width="1200">
</picture>

<p align="center">
  <strong>Markdown 转 Word · 可编辑 DOCX · 在线与本地</strong>
</p>
<!-- readme-badges:start -->
<p align="center">
  <a href="https://seu-peter.github.io/md2word/"><img src="docs/assets/badges/online.svg" alt="在线使用"></a>
  <a href="#开始使用"><img src="docs/assets/badges/start.svg" alt="开始使用"></a>
  <a href="docs/usage.md"><img src="docs/assets/badges/guide.svg" alt="使用指南"></a>
  <a href="https://github.com/SEU-Peter/md2word/tree/main"><img src="docs/assets/badges/version.svg" alt="当前分发方式：源码版"></a>
  <a href="https://github.com/SEU-Peter/md2word/commits/main/"><img src="docs/assets/badges/updated.svg" alt="最近更新"></a>
</p>
<!-- readme-badges:end -->

md2Word 将 Markdown 内容排版为参考公文样式的可编辑 Word 文档。用标题与专用字段组织内容，自动处理页面、字号、段落和落款，再导出 `.docx` 继续编辑。

> **请勿在公开网页上传或处理涉密文件。** 涉密文件请下载源码，在符合要求的本地环境部署后处理。

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/guide-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/guide-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/guide-dark.svg">
  <img alt="识别结构：识别标题与专用字段，得到文档结构；应用排版：设置字号、行距与页面，得到排版后的文档；导出 Word：生成可编辑 DOCX，得到可编辑 DOCX。" src="docs/assets/guide-light.svg" width="1200">
</picture>

## 开始使用

1. 打开 **[在线工具](https://seu-peter.github.io/md2word/)**，或按使用指南在本机部署。
2. 写入 Markdown，用标题层级与“副标题：”“落款：”“日期：”等字段组织文档。
3. 导出 DOCX，在 Word 或 WPS 中核对字体、版式与内容，再继续编辑或使用。

> 生成的文件可以继续编辑。最终字体取决于打开文档的电脑；需要相应方正字体时，请在目标电脑安装并核对版式。

## 主要功能

| 功能 | 可以完成的工作 | 关键细节 |
| --- | --- | --- |
| **结构化写作** | 识别四级标题、普通段落、加粗和附件说明 | 副标题、落款、日期使用专用字段 |
| **参考版式** | 设置 A4 页面、段落字号、页边距与页码 | 中文字体分级，西文数字使用 Times New Roman |
| **可编辑导出** | 在浏览器或本地生成标准 DOCX | 未写标题时仍可导出，文件可按日期命名 |

## 下载与版本

| 入口 / 平台 | 当前版本 | 获取方式 |
| --- | --- | --- |
| 在线网页 | **main · 当前源码** | [浏览器打开](https://seu-peter.github.io/md2word/) |
| 本地部署 | **源码版** | [下载源码](https://github.com/SEU-Peter/md2word/archive/refs/heads/main.zip) |
| GitHub Release | **尚未建立** | 当前通过网页与源码分发 |

开发配置中的 1.0.0 不代表已经发布同名安装包。当前没有独立客户端 Release；在线版与本地部署的使用方法见 [使用指南](docs/usage.md)。

## 数据与使用边界

- 公开网页不用于涉密文档；需要时在符合要求的环境中运行本地版本。
- 在线网页由浏览器直接生成 DOCX；本地 Python 服务仅供本机访问。
- 参考排版不能替代对正式文稿的人工校核，导出后请检查字体、标题、落款和页码。
- 仓库只保留匿名示例；实际文稿和生成结果不应提交到版本库。

## 文档与开发

| 文档 | 内容 |
| --- | --- |
| [使用指南](docs/usage.md) | 详细操作、运行条件与常见问题 |
| [视觉资源维护](docs/readme-design.md) | 同系列封面、功能图解与网页字标 |
| [发布规范](docs/releasing.md) | 版本、附件、徽章与发布检查 |

从源码开始：

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python app.py
```

本地入口为 <http://127.0.0.1:8767/>。网页开发使用 `npm ci`、`npm run build` 与 `npm test`，详见 [使用指南](docs/usage.md)。

## 授权与作者

© 2026 万晔 · Designed by **Wan Ye** · [All in WAN 工具集](https://github.com/SEU-Peter/All-in-WAN)

项目自身尚未声明开源许可证。字体与第三方组件的授权以随附资源为准。 文档图解使用 Lucide，原始授权见 [图标许可证](docs/assets/licenses/Lucide.txt)；封面字标的字体授权见 [字体许可证](docs/assets/licenses/Pacifico.txt)。
