# GRAWS v1.5 安装、更新与验收

**显示名称：GRAWS v1.5；稳定 Skill ID：geological-academic-writing。** 保留原仓库和调用名，避免每次迭代安装为另一份同名功能。核心 Skill 是纯文本指令，不依赖 Python 或外部 MCP；可选安装管理工具要求 Python 3.9+，只使用标准库。安装管理工具不联网、不上传用户文件、不修改 Codex 配置或其他技能。

## 1. Codex 自带安装器（首次安装）

在 Codex 输入：

> 使用 $skill-installer 安装 https://github.com/CGD040507/geological-academic-writing 的根目录 Skill。仓库内路径为 .，安装名称为 geological-academic-writing，使用用户级 ~/.agents/skills 目录，保留全部配套文件。安装后检查版本与可发现性。

如果安装器要求显式参数，按所用版本的帮助指定 --repo CGD040507/geological-academic-writing --path . --name geological-academic-writing --dest 用户目录下的 .agents/skills；不要把路径 . 自动当作安装名称。安装器默认目录可能因 Codex 版本而异，以官方文档及实际安装日志为准。若安装器不支持仓库根路径或本地目录，采用下面的手动/脚本方式。已安装版本不要重复安装到另一个扫描位置。

## 2. Windows PowerShell：独立源码目录 + 安装工具（推荐）

在不属于 Codex Skill 扫描目录的普通工作目录运行：

    git clone https://github.com/CGD040507/geological-academic-writing.git GRAWS-source
    cd GRAWS-source
    py -3 scripts/manage_skill.py validate
    py -3 scripts/manage_skill.py install

若没有 py 启动器，改用 python（确认 Python >= 3.9）。macOS/Linux 用 python3 替换 py -3。首次安装默认目标为用户目录 .agents/skills/geological-academic-writing；项目级安装可使用：

    py -3 scripts/manage_skill.py install --project-root "D:\your-project"

--project-root 应为已有项目根目录。脚本只复制固定的14个发布文件；不会复制 .git、原始论文、缓存或其他本地文件。先检查源包和暂存副本，已有目标默认拒绝覆盖。

## 3. 更新已安装版本

在独立源码目录 GRAWS-source 中先确认没有未提交的源码更改，再运行：

    git status --short
    git pull --ff-only
    py -3 scripts/manage_skill.py validate
    py -3 scripts/manage_skill.py install --update

项目级更新须加与首次安装相同的 --project-root。--update 仅替换现有目标，不会自动创建第二份。旧目标完整移到同一 .agents 下的 skill-backups 目录，包含用户自己的改动；新版本校验失败不替换旧版，最终改名失败时尝试恢复旧目标。若系统权限、文件占用、磁盘或恢复操作异常，按终端报错和实际备份路径人工核查；不是所有操作系统故障均可自动回滚。不要并发运行安装器。回滚时关闭 Codex，先把当前安装移出扫描目录，再把所需备份移回原技能目录；不要删除未检查的备份。旧版若位于其他扫描目录，先确认其实际路径，手动迁移/停用以避免重复 ID，脚本不搜索或删除其他位置。

## 4. 无 Python 的手动安装

从 GitHub 下载源码 ZIP，解压并找到直接包含 SKILL.md 的目录，重命名为 geological-academic-writing，再将完整目录复制到用户 .agents/skills 或项目 .agents/skills。不能只复制 SKILL.md。不要在未知状态下覆盖已有同名目录；先备份至扫描目录之外。固定版本以对应提交 SHA 的源码 ZIP 为准；main 是可变分支。未创建 GitHub Release 时不将 main 下载地址称为固定版本。

## 5. 本地检查与 Codex 调用

    py -3 scripts/manage_skill.py validate
    py -3 -m unittest discover -s tests -v

第二条在源码或已安装目录运行；工程测试使用临时目录和合成包夹具，不访问网络或真实安装。校验器检查本项目固定元数据格式、UTF-8、14个必要文件和核心引用，不是通用 YAML 解析器，也不代表模型行为通过。

在 Codex 新会话输入 $geological-academic-writing，若未显示则重启 Codex，并检查扫描目录、重复 ID、SKILL.md 与界面元数据。实际写作验收用例见 tests/writing-evals.md，历史学科测试见 references/validation-and-examples.md 和 references/chinese-geological-prose.md。

官方参考：
- https://developers.openai.com/codex/skills
- https://agentskills.io/specification
- https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/skill-creator/references/openai_yaml.md
- https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md

说明：本项目不依赖 GitHub 插件、MCP 或模型 API 密钥即可作为本地指令 Skill 使用；Codex 自身的安装、授权、网络及模型运行条件仍由用户环境决定。
