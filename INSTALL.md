# GRAWS v1.81 安装、更新与验收

技能 ID 为 `geological-academic-writing`，显示名为 `GRAWS v1.81`。以下操作适用于本地文件夹或解压后的版本。仓库默认分支可能与本地版本不同。使用前先看 `SKILL.md` 中的版本号。

## 1. 仅检查本地包

在直接包含 `SKILL.md` 的目录运行以下命令。管理脚本仅用 Python 3.9 及以上标准库。Windows 若使用 Python 启动器，可以将 `python` 换为 `py -3`。

```powershell
python -B scripts/manage_skill.py validate
python -B -m unittest discover -s tests -v
```

校验覆盖17个必要文件、版本与标题一致性、主指令引用、UI 元数据、关键章节表格、评测编号及本地链接。测试在临时目录中检查安装、更新、备份、失败恢复及负向契约（共 18 项用例），不改动现有安装。工程检查不能替代[写作验收任务](tests/writing-evals.md) E01–E22 和[学科回归题](references/validation-and-examples.md)。

## 2. 选择安装位置

在决定启用之前，检查用户目录下 `.codex/skills`、`.agents/skills` 及项目的 `.agents/skills` 是否已有同名技能。避免在多个位置重复安装。脚本默认写入用户目录下的 `.agents/skills/geological-academic-writing`，不会自动迁移其他位置的旧版。

首次安装时，从扫描目录之外的独立源码副本任选一条命令。第二条中的项目路径应替换成实际目录。

```powershell
python -B scripts/manage_skill.py install
python -B scripts/manage_skill.py install --project-root "D:\your-project"
```

手动安装时将包含入口文件和所有子目录的完整文件夹复制到所选扫描目录，保留文件夹名称。先备份旧目录，避免把新旧文件混到一起。纯文本使用无需安装 Python。

## 3. 更新及回滚

仅当已有安装位于脚本管理的目标目录时使用下列命令。项目级安装需附加首次使用的 `--project-root` 参数。运行时不要并发使用安装器。

```powershell
python -B scripts/manage_skill.py install --update
```

脚本先校验源码和临时副本，再将原目录完整移动到同一 `.agents` 下的 `skill-backups`。如果新副本改名失败，会尝试恢复旧版。遇到权限或占用错误时核对实际路径。手工回滚时先关闭使用该技能的会话，将当前副本移出扫描目录，再把备份恢复到原路径。未确认前保留两个版本。

启用后在新会话中用 `$geological-academic-writing` 进行写作测试，核对版本、读取文件和实际输出。若旧版位于 `.codex/skills`，应先确定要继续使用的安装位置，勿直接执行另一位置的更新命令。
