# VS Code 主题工作流

> 给一张色卡，产出一套完整的 VS Code 主题扩展——Light 和 Dark 两套变体、每套 144 个界面配色、真实编辑器截图、双语 README、通过校验的 VSIX，以及推送好的 GitHub 仓库。八步走完，其中两处停下来等你确认。

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skills-skill-blue.svg" alt="Agent Skills">
  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Pillow-required-orange.svg" alt="Pillow">
  <img src="https://img.shields.io/badge/vsce-required-orange.svg" alt="vsce">
  <img src="https://img.shields.io/badge/gh%20CLI-required-orange.svg" alt="gh CLI">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT">
</p>

简体中文 | [English](README.md)

这是一个 **Agent Skill**，专门做一件事：你给一张喜欢的色卡，它把色卡变成完整的 VS Code 主题扩展。配色采样、撞色判断、两词命名、扁平 logo 候选、144 色的 Light/Dark 主题 JSON、真实 VS Code 截图、双语 README、校验、VSIX 打包和 GitHub 推送，都有现成流程；也能修一套已有的 GPT 主题或过期主题。

一份代码，四个宿主：**WorkBuddy**、**CodeBuddy**、Claude Code 和 Codex 读的是同一份 `SKILL.md` + `scripts/` + `references/`。

---

## 从色卡到主题

| 你提供 | 得到 |
|---|---|
| 一张喜欢的色卡 / 配色图（截图、图片，或直接给色值）。一张卡 = 一套变体。 | 一套 VS Code 主题：编辑器、标题栏、侧边栏、状态栏、按钮、活动栏和强调色都取自这张卡，每套变体 144 个界面配色。 |
| 两次简单选择：文件夹名和 logo 候选。 | Light + Dark 两套变体、128×128 扁平 logo、真实编辑器截图、双语 README、通过校验的 VSIX，以及 GitHub 仓库。 |

> **真实截图，不用画。** 每套变体都在跑着主题的真实 VS Code 窗口里截取，截完还要把标题栏、活动栏像素和主题 JSON 逐项比对。宽度不足 1000 px 的截图判为失败，单独重拍。

---

## 安装

### 一条命令装到本机所有宿主

```bash
git clone https://github.com/vaxicy/vscode-theme-workflow.git
cd vscode-theme-workflow
py -3 install.py
```

`install.py` 会探测本机存在哪些宿主目录，然后全部装上：

```text
skill   : /path/to/vscode-theme-workflow
command : install (link)

  workbuddy  WorkBuddy       link  ~/.workbuddy/skills/vscode-theme-workflow
  codebuddy  CodeBuddy       link  ~/.codebuddy/skills/vscode-theme-workflow
  claude     Claude Code     link  ~/.claude/skills/vscode-theme-workflow
  codex      OpenAI Codex    link  ~/.codex/skills/vscode-theme-workflow
```

默认是 **`link`**（Windows 用目录联接，POSIX 用符号链接），克隆目录始终是唯一源，`git pull` 一次所有宿主同步更新。`--copy` 则复制出独立副本；宿主不支持链接时脚本会自动降级为复制并提示。

只装 WorkBuddy 和 CodeBuddy：

```bash
py -3 install.py --hosts workbuddy,codebuddy
```

| 参数 | 作用 |
|---|---|
| `--hosts workbuddy,codebuddy` | 只装指定宿主，可选 `workbuddy`、`codebuddy`、`claude`、`codex` |
| `--copy` | 用独立副本，不建链接 |
| `--mode link\|copy` | 显式指定方式，默认 `link` |
| `--list` | 只看探测结果，不改动 |
| `--dry-run` | 打印将执行的操作 |
| `--uninstall` | 从指定宿主移除 |
| `--force` | 目标位置已有别的东西时也替换 |

目标位置如果已经是这个 skill，会被替换；如果放的是别的东西，脚本跳过并报告，加 `--force` 才覆盖。装完记得重启宿主，让它重新扫描 skills 目录。

### 各宿主的技能目录

| 宿主 | 用户级 | 项目级 |
|---|---|---|
| WorkBuddy | `~/.workbuddy/skills/` | `.workbuddy/skills/` |
| CodeBuddy | `~/.codebuddy/skills/` | `.codebuddy/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`） | `.codex/skills/` |

⚠️ 文件夹名必须和 `SKILL.md` 里的 `name` 字段一致（`vscode-theme-workflow`）。改了目录名就要同步改 frontmatter。

### 手动安装（Windows，不需要管理员权限）

```powershell
cmd /c mklink /J "%USERPROFILE%\.workbuddy\skills\vscode-theme-workflow" "C:\src\vscode-theme-workflow"
cmd /c mklink /J "%USERPROFILE%\.codebuddy\skills\vscode-theme-workflow" "C:\src\vscode-theme-workflow"
```

macOS / Linux 用 `ln -s <源目录> <目标目录>`。WorkBuddy 和 CodeBuddy 直接从 skills 目录发现技能；Claude Code 和 Codex 还可以用 `adapters/` 里提供的入口语句。

### 运行依赖

```bash
py -3 -m pip install pillow
npm install -g @vscode/vsce
```

- Python 3.10+，带 Pillow（本机用 3.14 开发）。Windows 上 `python` 别名失效时，用 `py -3` 更稳。
- Node.js，且 `vsce` 在 PATH 上，用来打包 VSIX。
- `gh` 命令行并已登录 GitHub，用来创建仓库和推送。
- 本地装好的 VS Code，配合随附的截图脚本拍真实截图。

---

## 这个 skill 做什么

流程刻意分阶段，不要合并。八步走完，其中两处停下来等你确认。

| 阶段 | 产出 | 是否暂停 |
|---|---|---|
| 1. 输入与配色采样 | 分类好的请求、每张卡的精确色值、色带对照表 | — |
| 2. 撞色判断 | 与所有 `*-theme/themes/*.json` 的最近邻距离 | — |
| 3. 命名 | 4 个两词结合的 `<word>-<word>-theme` 名字，推荐其中 1 个 | ✅ 选名字 |
| 4. 搭建目录与 logo 候选 | 按模板建主题目录、6 个扁平代码绘制的 logo 候选（浅/深总览图） | ✅ 选 logo |
| 5. 构建变体 | 定稿 logo、`package.json`、Light + Dark 两套各 144 色的主题 JSON、身份色键复查 | — |
| 6. 截图与演示 | 演示项目内容换成主题相关文案、每套变体拍一张真实 VS Code 窗口、像素校验 | — |
| 7. README 与校验 | 带 logo、徽章和截图的双语 README，`validate_theme.py` 通过 | — |
| 8. 打包与推送 | `vsce` 打出 VSIX、创建 `vaxicy/<slug>` 仓库、提交并推送 | — |

logo 选定之前，不建主题 JSON、不拍截图、不写 README、不打包 VSIX、不建 GitHub 仓库。

每个主题都由 `<主题目录>/theme.config.json` 驱动：配色、变体名、撞色设置、logo 选择、GitHub slug 和 VSIX 路径全写在里面。宿主相关的路径一律不写死在脚本里。

### GPT 主题修复

用户给一套已有的 GPT 主题或过期主题时，先检查 `package.json`、README、截图、素材、演示项目、远程地址和 LICENSE，再修过期的演示内容、重复变体、缺失变体、错误远程、LICENSE 标题和 package 描述。只有用户要求、或主题本身是新建的，才重新打包。

完整清单见 `references/gpt-theme-repair.md`。

---

## 硬性规则

- 色卡数量决定变体数量，除非用户另行指定。
- 命名和 logo 是两道独立的确认关；数字选项按最近一次给出的选项列表解读。
- 每套主题都要同时有 Light 和 Dark 两个变体。
- 每套变体 144 个界面配色；修 GPT 主题时若基线不同，保留并说明其基线。
- 截图必须来自真实 VS Code 窗口，不用示意图；宽度不足 1000 px 判为失败。
- README 图片用相对路径；用户没要求就不加单独的 banner。
- 配色采样和色距判断一律用 `py -3` 走实测值，不靠肉眼估。
- 校验通过后才推送。

反复出现的问题和文案用词规则都写在 `references/` 里（见下）。

---

## 目录结构

```text
vscode-theme-workflow/
├── SKILL.md                       技能定义：触发条件 + 八阶段必走流程
├── install.py                     一条命令装到本机所有宿主
├── README.md / README.zh-CN.md    本文档
├── LICENSE                        MIT
├── adapters/
│   ├── AGENTS.md.snippet          Codex 入口语句
│   └── CLAUDE.md.snippet          Claude Code 入口语句
├── assets/templates/              主题配置、构建/校验/截图/图标脚本、
│   │                              README 与演示项目模板、git/vscode 忽略模板
├── references/                    配色与撞色、命名、用户偏好、logo 候选、
│   │                              主题构建、截图与 README、GPT 修复、发布清单
└── scripts/
    ├── sample_palette.py          从色卡采样精确色值
    ├── check_collision.py         与主题库做色距比对
    ├── init_theme.py              按模板生成主题目录
    ├── generate_logo_candidates.py  生成 6 个扁平透明 logo 候选 + 总览图
    ├── export_icon.py             把选中的 logo 导出成各尺寸图标
    ├── run_project_step.py        运行项目内的构建步骤
    ├── validate_theme.py          校验配色、截图、manifest、版本
    └── package_release.py         用 vsce 打出 VSIX
```

## 许可

MIT，见 [LICENSE](LICENSE)。生成的主题沿用各自目录里由 `init_theme.py` 写入的许可文件。
