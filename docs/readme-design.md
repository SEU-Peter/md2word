# md2Word README 视觉资源

[项目首页](../README.md) · [使用指南](usage.md) · [发布规范](releasing.md)

README 使用与 ExcelBomb 相同的展示顺序：封面、简短定位、入口徽章、功能图解、开始使用、主要功能、下载与版本、数据边界、文档与开发、作者与授权。长操作说明保存在使用指南，首页不使用界面截图，也不在正文标题中重复加入小图标。

## 维护配置与图片

[readme-design.json](readme-design.json) 保存本项目文案、独立配色和三组输入—操作—结果。封面右侧插画和流程中的示意图均为矢量；封面字标直接读取网页使用的 `assets/design/pacifico.ttf` 后转为轮廓，不要求访客安装字体。

```sh
python3 scripts/readme_design.py
python3 scripts/readme_design.py --check
python3 scripts/build-readme-badges.py --check
```

生成的资源包含浅色、深色封面，以及桌面、手机各两种主题的功能图解。README 通过 `<picture>` 按主题和屏幕选择；本地 SVG 与图标源文件随仓库提供，不依赖图片服务获取私有仓库状态。

## 字标与图标

只在修改网页字标或字体后重新生成轮廓。可在独立虚拟环境中安装字体处理依赖：

```sh
python3 -m venv .readme-venv
.readme-venv/bin/pip install -r scripts/requirements-readme.txt
.readme-venv/bin/python scripts/build-readme-wordmark.py
python3 scripts/readme_design.py
```

`.readme-venv/` 属于本机开发依赖，不进入版本管理。字标生成后保存在 `assets/wordmark.svg`；日常重新生成封面与图解只使用 Python 标准库。

图解只在必要位置复用 Lucide 图标。固定来源与对应文件记录在 [图标源清单](assets/icons/source/manifest.json)，[图标许可证](assets/licenses/Lucide.txt) 与字体许可证一并保存。

## 修改后检查

检查浅色和深色、桌面和手机宽度下的文字、插画、徽章换行、下载入口及指南链接。图解和 README 中的功能、版本与运行边界应与程序和实际 Release 一致，不能把源码的新变化写成旧安装包已包含的功能。

本流程只维护文档与图片，不修改应用功能，也不自动打标签、重建安装包或发布 Release。
