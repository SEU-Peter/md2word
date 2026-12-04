# 公文 Markdown 排版

将 Markdown 转换为符合参考公文范本版式的可编辑 Word 文档。可使用 [网页版本](https://seu-peter.github.io/md2word/)，也可在本地部署。

<!-- readme-badges:start -->
<p align="center">
  <a href="https://seu-peter.github.io/md2word/"><img src="docs/assets/badges/online.svg" alt="在线使用"></a>
  <a href="#本地使用"><img src="docs/assets/badges/start.svg" alt="本地部署"></a>
  <a href="#markdown-约定"><img src="docs/assets/badges/guide.svg" alt="使用指南"></a>
  <a href="https://github.com/SEU-Peter/md2word/tree/main"><img src="docs/assets/badges/version.svg" alt="当前分发方式：源码版"></a>
  <a href="https://github.com/SEU-Peter/md2word/commits/main/"><img src="docs/assets/badges/updated.svg" alt="最近更新"></a>
</p>
<!-- readme-badges:end -->

> 请勿在网页上上传或处理涉密文件。涉密文件请下载本仓库并在本地部署后处理。

## 本地使用

下载或克隆本仓库。在 macOS 中双击 `启动公文排版.command`；首次运行会在本目录创建 Python 虚拟环境并安装 `python-docx`，然后打开 `http://127.0.0.1:8767`。其他系统可运行 `python3 -m venv .venv`、`.venv/bin/pip install -r requirements.txt`、`.venv/bin/python app.py`。可用 `MD2WORD_PORT` 环境变量指定其他端口。

网页版本由浏览器直接生成 `.docx`，无需 Python。开发与预览网页版本：运行 `npm ci`、`npm run build`，再用静态文件服务打开 `dist/`。GitHub Actions 会在推送到 `main` 后自动运行测试、构建并部署 GitHub Pages。

## Markdown 约定

- `# 标题`：文件标题，方正小标宋 GBK 二号、居中。
- 没有 `# 标题` 也可以导出；正文不会补写标题，下载文件以当天日期命名（如 `2026-10-15.docx`）。
- `副标题：`：标题下方的居中副标题；不需要时删除此行。
- `##`：一级标题，方正黑体 GBK 三号，首行缩进两字。
- `###`：二级标题，方正楷体 GBK 三号，首行缩进两字。
- `####`：三级标题，方正仿宋 GBK 三号，首行缩进两字。
- 普通段落：方正仿宋 GBK 三号，首行缩进两字。
- 正文、列表及附件说明中的 `**重点**` 或 `__重点__` 会以真正的 Word 加粗显示；其他正文保持常规字重。标题和落款沿用原有加粗格式。
- `密级：`、`落款：`、`日期：`：专用字段。落款上空两行；落款和日期均位于文末右侧、右对齐。
- `附件：`：附件说明，位于新段落。

西文数字使用 Times New Roman。文档为 A4，页边距为上、下 2.54 cm，左、右 3.175 cm；页眉 1.5 cm、页脚 1.75 cm；使用范本的每页行网格。页码居中、Times New Roman 四号加粗且不加横线。

## 说明

仓库只含匿名示例，不含案件材料。生成的 `.docx` 可在 Word/WPS 中继续编辑。要得到方正字体的最终外观，请确保打开文档的电脑已安装方正小标宋 GBK、方正黑体 GBK、方正楷体 GBK 和方正仿宋 GBK。

## 维护与发布

[发布规范](docs/releasing.md) · [All in WAN 工具集](https://github.com/SEU-Peter/All-in-WAN)
