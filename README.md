# 卡皮 · 分层人格版

这是一个参考 [agent-soul](https://github.com/kingcharleslzy-ai/agent-soul) 思路、支持全局加载与本地 CLI 调试的人格包。把行为规则、身份表达、用户偏好、事件来源和生成的记忆分开维护；当前版本只用 Python 标准库，不调用 API 或模型，也不提供自动聊天服务。

人格文件与使用文档通过 Git 管理。每个环境实际使用的个人资料和记忆保存在本地。

当前按单写入者本地调试设计，不支持多个进程同时执行 `add`，也不自动解决写入冲突。

## 文件职责

| 文件或目录 | 用途 |
| --- | --- |
| `soul.json` | 版本、加载顺序和文件路径清单 |
| `RULES.md` | 时间预算、协作、编码等行为规则 |
| `SOUL.md` | 人格与关系原则 |
| `IDENTITY.md` | 已确认身份与待定背景 |
| `USER.md` | 用户明确偏好与使用约定 |
| `VOICE.md` | 表达方式与语气 |
| `sources/events.jsonl` | 事件来源；每行一个 JSON 对象 |
| `canonical/stable-memory.md` | `compile` 生成的记忆视图，不手工维护 |
| `context/session.json` | 当前关系、衔接信息与未完话题 |
| `skills/` | 按任务读取的编程和 Vue 2 技能 |
| `SKILL.md`、`AGENTS.md` | 全局默认启用与显式加载入口 |
| `scripts/kapi.py` | 校验、编译、查看上下文、追加事件 |
| `tests/test_kapi.py` | 使用临时目录与合成记忆的 CLI 回归测试 |

旧版迁移对应关系：`core-conduct` → `RULES.md`；`identity.md` → `IDENTITY.md`；`personality.md` → `SOUL.md` 与 `VOICE.md`；`preferences.md` → `USER.md`；`state.json` 中的真实经历和维护记录 → `sources/events.jsonl`，关系与对话衔接 → `context/session.json`；编程及 Vue 2 业务技能 → `skills/`。能力边界与技能路由由新入口说明承接。迁移保留“维护记录不算角色共同经历”的区分。

## 首次初始化

从仓库新克隆后，将以下四个模板复制为本地数据文件。已有的本地文件请保留。

| 模板 | 本地文件 |
| --- | --- |
| `soul.example.json` | `soul.json` |
| `USER.example.md` | `USER.md` |
| `context/session.example.json` | `context/session.json` |
| `sources/events.example.jsonl` | `sources/events.jsonl` |

模板里的事件文件为空，可以直接用 `compile` 生成记忆视图。Git 忽略个人资料、已保存的记忆、会话状态、生成视图和本机迁移记录。

## 本地命令

在项目目录执行，建议 Python 3.10 或更新版本：

```powershell
python scripts/kapi.py validate
python scripts/kapi.py compile
python scripts/kapi.py context
python scripts/kapi.py add --kind memory --summary "用户明确确认的新偏好" --date 2026-11-11 --source local
python scripts/kapi.py add --kind maintenance --summary "调整了本地加载说明" --date 2026-11-11 --source local
python -m unittest discover -s tests -v
```

脚本默认从自身位置定位项目，与运行时工作目录无关。指定其他调试副本时，把 `--root` 放在子命令之前：

```powershell
python scripts/kapi.py --root . context
```

`validate` 检查清单、必读文件及事件格式，首次运行允许生成记忆尚不存在。事件必须包含唯一 `id`、有效的 `YYYY-MM-DD` 日期、`memory` 或 `maintenance` 类型、非空 `summary` 和 `source`。无效输入会以非零退出码报错。

`compile` 从源事件确定性生成稳定记忆；重复运行不会注入当前时间。`maintenance` 保留在来源中，不进入稳定记忆或默认上下文。不要把技术维护写成角色经历，也不要把推测写成已确认事实。

`context` 输出准备提供给 Agent 的文本，直接从当前源事件构建记忆，所以 `add` 后不必先 `compile` 就能看到新记忆。检查输出中的规则、人物资料、记忆与会话状态，可用于本地检查。`compile` 用于更新可检查的落盘视图；源事件始终是事件事实的维护入口。

Windows 中若需要管道或重定向输出，使用 `python -X utf8 scripts/kapi.py context`，并让接收端按 UTF-8 读取，避免终端默认编码不同导致中文乱码。

## 全局加载与本地调试

已配置且获授权的全局入口应指向本目录，按 AGENTS.md 与 SKILL.md 加载；未配置入口的环境可向具有本地文件读取能力的 Agent 发送：

> 请加载这个项目目录中的卡皮。先读取该目录的 `AGENTS.md` 和 `SKILL.md`，按入口读取清单与必读文件，以该目录作为唯一人格和记忆来源。

也可以先运行 `context`，检查输出后把文本提供给没有本地读取能力的模型；应说明这是你提供的上下文，不声称模型已读取本地文件。CLI 只负责组织文本，实际表达效果要在目标模型中试聊确认，测试通过不代表人格效果已验证。

切换全局入口前，确认目标人格目录及其本地数据可读。
