# Report Format Standard

可供不同 AI agent 复用的中文科研报告与图表排版技能。采用标准 `SKILL.md` 入口，核心规范不依赖特定模型、插件、操作系统或私人文件。

A portable agent skill for readable Chinese technical reports and scientific figures. The package contains formatting instructions, relative references and synthetic examples—not research data or a report-generation service.

## 格式特点

- 单栏工程论文风格；不是IEEE官方投稿模板。
- 中文仿宋，英文、数字及可支持的数学符号 Times New Roman。
- Word使用可编辑公式，HTML/PDF正确渲染数学公式。
- 默认黑色参考线、蓝色估计线、红色误差线，并通过线型区分。
- 表格、图注、单位、时间定义清晰；交付前逐页检查。

![Synthetic comparison example](figure-comparison.png)

[查看完整格式规范](format-specification.md) · [下载后打开HTML示例](preview.html)

## 获取

```sh
git clone https://github.com/chenyq1993/report-format-standard.git
```

也可以在GitHub选择 Code → Download ZIP 后解压。

## 给 agent 使用

支持个人技能目录的 agent：将整个仓库文件夹命名为 `report-format-standard`，放进该 agent 的技能目录，不要只复制 `SKILL.md`。目录位置以对应产品的说明为准。

Codex 用户可将该文件夹放入 `${CODEX_HOME}/skills/`；未设置 `CODEX_HOME` 时使用 `~/.codex/skills/`。若系统要求重新加载技能，请重新载入后使用。

示例提示词：

> 使用 $report-format-standard 将这份技术分析整理成单栏Word和PDF报告，保留可编辑公式及所有图表。

不支持技能自动发现的 agent：直接让其阅读 `SKILL.md` 及其中链接的相对路径资源。调用此技能不会获得文件、网络、发布或软件安装的额外权限。

## 文件说明

| 文件 | 用途 |
|---|---|
| `SKILL.md` | agent入口与核心规则 |
| `format-specification.md` | 版面、字体、表格、公式及图形详细规范 |
| `preview.html` | 通用视觉示例，浏览器打开即可 |
| `report.mplstyle` | Matplotlib科研图默认样式 |
| `make_example.py` | 使用合成曲线生成示例图片 |
| `validate_package.py` | 校验结构、相对链接和公开包内容 |

## 可选：重新生成示例

```sh
python -m pip install -r requirements-example.txt
python make_example.py --output-dir .
python validate_package.py
```

格式规范本身不需要Python。示例脚本需要NumPy和Matplotlib。安装依赖不会提供字体；请使用环境中合法可用的仿宋和Times New Roman。缺少字体时脚本给出清晰错误，不会静默换字体。若字体文件存在但未被发现，可以通过 `--font-file` 逐个指定本机字体文件；字体路径不会写入生成图片或仓库文件。

## 复用原则

用户的新要求和强制投稿模板优先。可以采用A4、调整图形布局或缩短章节，但不要牺牲可读性。示例图是人工合成数据，不可引用为实验结果。此仓库不含私人报告、工程源码、实验数据、账号信息、字体文件或本机绝对路径。

## License

MIT，见 [LICENSE](LICENSE)。该许可只覆盖本仓库原创内容；不为外部字体、工具或第三方资料授予许可。
