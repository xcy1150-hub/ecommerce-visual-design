# 电商视觉设计 · ecommerce-visual-design

为 Codex 提供中文电商图片工作流程，支持抖音、微信小店、快手、拼多多、淘宝和京东。可以只做策划、诊断已有图片，也可以制作商品主图、详情图、主页背景、品牌头像、直播背景和透明贴片。

## 安装

把下面这句话发给 Codex。

> 请使用 $skill-installer 从 https://github.com/xcy1150-hub/ecommerce-visual-design 安装电商视觉设计 Skill。SKILL.md 位于仓库根目录，安装目录名为 ecommerce-visual-design。若已有同名版本，请先提示我。

也可以[下载 ZIP](https://github.com/xcy1150-hub/ecommerce-visual-design/archive/refs/heads/main.zip)，解压后把包含 `SKILL.md` 的文件夹改名为 `ecommerce-visual-design`，放入 `~/.codex/skills/`。Windows 默认路径为 `%USERPROFILE%\.codex\skills\ecommerce-visual-design\SKILL.md`。保留 agents、references 和 scripts 三个子目录。重启 Codex 后输入 `$ecommerce-visual-design` 调用。

## 第一次使用

上传清晰的产品原图和包装信息，说明平台、用途、数量和已核实的卖点。可以直接复制以下示例。

> $ecommerce-visual-design 根据我上传的商品照片，为抖音小店策划 5 张方形主图。先列出每张图要回答的购买问题、构图和文案，等我确认后再做一张样稿。

> $ecommerce-visual-design 只诊断这张直播背景，检查主播站位、商品展示区和手机端文字可读性，先不改图。

新设计默认先确认方案，再确认一张样稿，最后批量制作。局部改稿可直接指出要修改的文字或位置。

## 使用条件

- 实际出图需要当前环境支持图像生成和参考图编辑。仅策划时无需安装图像处理依赖。
- 使用附带的 Python 脚本时需要 Pillow，可运行 `python -m pip install Pillow`。示例字体路径请按自己的系统调整。
- 请自行核实商品信息、广告文案与素材授权。发布前对照实物检查包装、商标、规格和数量。

[查看工作流程](SKILL.md) · [参考来源](references/sources.md) · [上游署名与许可](references/upstream-notices.md)
