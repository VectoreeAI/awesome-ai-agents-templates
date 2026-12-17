# Contributing / 贡献指南

Thanks for helping maintain this list. / 感谢帮忙维护这个列表。

This file is the maintenance guide for [Awesome AI Agent Templates](README.md) ([中文](README.zh.md)). It covers what gets listed, how a card is written, and how a pull request should be shaped.

本文件是 [Awesome AI Agent Templates](README.md)（[中文](README.zh.md)）的维护说明。它规定什么项目可以收录、卡片如何书写，以及 pull request 应该长什么样。

Entries live in [`data/templates/`](data/templates/), one YAML file per template. [`README.md`](README.md) and [`README.zh.md`](README.zh.md) are generated from those files. Edit a data file, then run:

条目在 [`data/templates/`](data/templates/)，每个模板一个 YAML 文件。[`README.md`](README.md) 和 [`README.zh.md`](README.zh.md) 由这些文件生成。修改数据文件，然后运行：

```bash
python3 scripts/generate_readmes.py
```

Do not hand-edit `README.md` or `README.zh.md`. PyYAML is required (`pip install -r requirements.txt`) the first time you run the generator on a machine that does not have it.

不要手改 `README.md` 或 `README.zh.md`。第一次在没有 PyYAML 的机器上运行生成器时，需要先安装（`pip install -r requirements.txt`）。

The preview grid replaces the old banners. Edit `PICKS` and `TASKS` in `scripts/entries.py` to change the bilingual selection and task shortcuts. Use an existing card name, add a 640 × 360 WebP under `assets/picks/` and credit the original in [image credits](assets/picks/README.md). These shortcuts do not affect inclusion. `assets/social-preview.png` remains available for GitHub's social preview.

首页用精选项目截图代替旧横幅。在 `scripts/entries.py` 的 `PICKS` 和 `TASKS` 里维护双语精选与任务导航，引用已有卡片名。缩略图用 640 × 360 的 WebP，放在 `assets/picks/` 下并[注明图源](assets/picks/README.md)。这些入口不影响收录。GitHub 社交预览仍可使用 `assets/social-preview.png`。

For each task, explain **when** to pick each project in a few words. Check that distinction against its upstream documentation. Keep `task-…` anchors stable: the [examples](examples/) link back to them.

同一任务下，用几个字说明**什么情况下选哪个项目**，并对照上游文档核实。保留 `task-…` 锚点，方便读者从[样例](examples/)返回对应任务。

Register copyable prompts in `EXAMPLES` in `scripts/entries.py`. Add `examples/<slug>.md` and `examples/<slug>.zh.md` with fictional inputs, a `text` fenced block, a worked answer inside `<details>` and a variation. The generator reuses the first example’s prompt on both homepages. Examples are separate from project cards and do not count as standalone projects.

在 `scripts/entries.py` 的 `EXAMPLES` 中登记样题。成对添加 `examples/<slug>.md` 和 `examples/<slug>.zh.md`，用虚构数据，把完整题目放在 `text` 代码块中，参考答案放在 `<details>` 里，再提供一个变体。生成器会将第一道题的对应语言版本同步到双语首页。样题不计入项目总数。

<a id="star-counts"></a>

## Star counts and weekly gains / 星标与本周增长

The [refresh workflow](.github/workflows/update-stars.yml) runs daily at 10:31 UTC on `main` or manually via Actions. It reads public GitHub `stargazers_count` totals, retains 14 UTC dates in [`data/stars.json`](data/stars.json), then regenerates both READMEs. The bot needs permission to push those three files to `main`. Normal PR checks and README generation never fetch counts.

[更新任务](.github/workflows/update-stars.yml)在 `main` 上每天 10:31 UTC（北京时间 18:31）运行，也可以从 Actions 手动触发。它读取 GitHub 公开的 `stargazers_count`，在 [`data/stars.json`](data/stars.json) 中保留最近 14 个自然日的数据，再生成双语 README。机器人需要向 `main` 推送这三个文件的权限。普通投稿检查和文档生成不联网采集星标。

★ is the upstream project's total at the displayed date, not this catalog's. The weekly list shows up to five positive net increases: latest total minus the total exactly seven UTC dates earlier. Ties sort by name. Only repositories present on both dates qualify. Missing observations are not zero; a run covering less than 95% of projects does not publish. Popularity is not a quality or safety rating.

★ 是标注日期当天各上游项目的累计星标数，不是本清单的星标。本周增长取最新快照减去恰好 7 天前的快照，只展示净增为正的前五项，同分按名称排序。两天都有数据才参与计算。缺失值不算零，覆盖率不足 95% 时不发布。热度不代表质量或安全性。

To refresh locally / 本地刷新：

```bash
python3 scripts/update_stars.py
python3 scripts/generate_readmes.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```

## What this list is / 这个列表是什么

A curated collection of AI agent templates for developers. Each entry is a `###` card: the project name and one sentence on what it does. Do not flatten a card into a one-line awesome-list bullet. The category is the `##` section the card sits under. Tags, the Vectoree sentence, and the Get started link stay in the data file and are not printed on the card.

面向开发者精选的 AI Agent 模板。每条都是一张 `###` 卡片：项目名，以及一句话说明它做什么。不要把卡片压成经典 awesome list 的一行链接。分类是卡片所在的 `##` 小节。标签、Vectoree 那一句和「开始使用」链接留在数据文件里，不印在卡片上。

Being listed means the entry met the rules below. It is not a quality ranking, and it is not a security review. Plenty of good software will never appear here, and a slot here proves nothing beyond those rules. We are not interested in being the judge of whose project is better in the abstract. The rules exist so that a developer who opens a category can trust the sentence and find a project people actually use.

收录只说明它符合下面的规则。这不是质量排名，也不是安全审查。很多优秀的软件永远不会出现在这里，而出现在这里也只说明它符合这些规则，不说明别的。我们无意充当「谁的项目更好」的裁判。这些规则只为一件事：让打开某个分类的开发者能够相信那句话，并找到一个真有人在用的项目。

A listing is not permanent. Repositories that are gone, archived, or long dormant are removed after a maintainer reviews them. Long dormant means no push to the default branch in 12 months (365 days). See [Decay scan](#decay-scan).

收录不是永久的。仓库消失、已归档或长期停更的条目，由维护者复核后移除。长期停更是指默认分支 12 个月（365 天）没有 push。见 [失效扫描](#decay-scan)。

## What it takes to be listed / 怎样才会被收录

- **Real, maintained, working code.** The repository contains a project a developer can run or build on. Placeholders, empty wrappers, and name-only repositories are not listed. / **真实、仍在维护、可以工作的代码。** 仓库里要有开发者能跑起来或在其上构建的项目。占位仓库、空壳和只有名字的仓库不收。
- **Not a pure aggregator.** A repository whose only content is a list of other projects, or a meta-package that installs other agents and ships no behavior of its own, is not an entry. List the projects, not the bundle. A project that composes those parts into something of its own — a workspace, a runtime, a studio — is judged as itself. / **不是纯聚合。** 内容只是一份其他项目的清单，或只负责装上别的 Agent、自己没有任何行为的元包，不单独占一条。收录项目本身，不收录花名册。如果它把这些部分组成了自己的东西——工作区、运行时、工作室——就按它自己来审。
- **People should recognize it and actually use it.** The bar is higher than a repository created the same day as the pull request. A brand-new repo that nobody is using yet can wait until it is a project other developers would look up by name. This is a judgment a maintainer makes by reading the project, not a clock. / **应当已经有人认得它，并且真的在用。** 门槛高于「和 pull request 同一天建出来的仓库」。还没有人使用的全新仓库可以等一等，直到它成为其他开发者会按名字来找的项目。这是维护者读过项目之后的判断，不是一个计时器。
- **The description states only what the project does**, in one sentence, with no superlatives and no marketing language. It is checked against the source. Numbers and feature names have to be true: if the sentence says "20+ CLI agents" or names a specific app, that is what the repository shows. Overstating is the thing that sends an otherwise fine project back. / **描述只说这个项目做什么**，一句话，不用最高级，不用营销用语。维护者会对照源码核对。数字和功能名称必须属实：写了「20 多个 CLI Agent」或点名了某个应用，仓库里就应当是那样。夸大是让一个本来不错的项目被退回的主要原因。
- **Categorize by what the project actually does**, not by where a submitter would like it to appear. Pick the closest category below. A near miss is fixed by the maintainer, not bounced. The taxonomy itself moves: a category that grows too broad can be split, and a name that stops being useful can be merged. That is maintenance, not a correction of your judgment. / **按项目实际做的事分类**，而不是按投稿者希望它出现的位置。从下面选最接近的一类。选得不够准时，由维护者直接改，不会因此退回。分类体系本身也会变：某一类大到扫不完就可以拆开，不再有用的名字可以合并。那是维护，不是在纠正你的判断。
- **Duplicates.** When two projects do the same thing, first-come is only a tiebreaker. The better-kept project wins, and that includes a better-kept fork. A fork is listed when it is the one people should use, or when it genuinely adds something. Being here first is not tenure. / **重复项目。** 两个项目做同一件事时，先来后到只用于打破平局。维护得更好的那个胜出，包括维护得更好的分叉。一个分叉可以被收录，当它才是人们该用的那一个，或者它确实多做了东西。先到不是终身职位。

Open source is the normal case, because a reader has to be able to inspect the project the card describes. Say so in the pull request if the license is unusual; the license line rules are below.

常态是开源，因为读者需要能查看卡片所描述的项目。许可证不寻常时请在 pull request 里写明；许可证一行的规则见下文。

Maintainers also add projects directly. The list grows through community pull requests and editorial curation.

维护者也会直接收录项目。列表由社区 pull request 和编辑收录共同生长。

## How a submission is read / 投稿如何被阅读

Formatting can be checked. A maintainer still reads the target repository before merge. A tidy card is not the decision.

格式可以被检查。合并之前，维护者仍会阅读目标仓库。卡片写得整齐并不是结论。

That read looks at:

这次阅读会看：

1. The code does what the sentence claims, including any numbers and feature names. / 代码与那句话一致，包括其中的数字和功能名称。
2. The category fits what the project does. A near miss is edited in place. / 分类与项目所做的事相符。不够准则直接改。
3. The repository is real working code, not a placeholder, an empty wrapper, or a pure aggregator. / 仓库是真实可用的代码，不是占位、空壳或纯聚合。
4. The project is not already covered. First-come breaks a tie; the better-kept project, including a better fork, is the one that stays. / 没有已被现有条目覆盖。先来后到只打破平局；留下的是维护得更好的项目，包括更好的分叉。
5. Nothing in the source is alarming on a plain reading — obfuscated code, credential theft, or install-time behavior a reader would not expect. This is a sanity check. **Being listed is still not a security review.** / 粗读源码时没有明显的危险信号——混淆代码、窃取凭据，或读者意料之外的安装期行为。这只是常识性检查。**收录仍然不是安全审查。**
6. The pull request does not edit unrelated entries. Another template's YAML file is unrelated. / pull request 没有改动与它无关的条目。另一个模板的 YAML 文件就是无关的。

Community pull requests that add entries, fix descriptions, move a project to a better category, or remove a dead project are all welcome.

欢迎社区 pull request 新增条目、修正描述、把项目调整到更合适的分类，或移除已经失效的项目。

The format-check workflow (`.github/workflows/format-check.yml`) runs on pull requests. It checks that the data files parse, that categories and license lines follow the rules below, and that both READMEs match a fresh generator run. A green check is a precondition. It is not the merge decision. It does not count stars, and it does not reject a repository for being created the same day as the pull request.

格式检查工作流（`.github/workflows/format-check.yml`）在 pull request 上运行。它检查数据文件能解析、分类和许可证一行符合下面的规则，以及两份 README 与重新生成的结果一致。检查通过只是前提，不是合并决定。它不数 star，也不因为仓库和 pull request 同一天创建就拒绝。

## One pull request, at most three new entries / 一个 pull request 最多新增三条

A pull request that adds entries may include **at most three new entries**, and it must not edit unrelated entries. The format check counts names that are not already `###` headings in the base `README.md`.

新增条目的 pull request **最多包含三条新条目**，并且不得修改与它无关的条目。格式检查会数那些在 base `README.md` 里还不是 `###` 标题的名字。

Reading a submission means opening that repository and checking the sentence against it. That work is per entry. A pull request that adds a large batch is many submissions in one coat, and the honest result is that none of them get read properly. Three is enough for a small set of related projects you maintain. If you have more, split the pull request, and send the ones you would keep if you could only keep a few.

阅读一份投稿意味着打开那个仓库，把描述对照进去核对。这是逐条的工作。一次塞进一大批，等于很多份投稿套了一件外衣，诚实的结果是没有一条会被认真读完。三条足够覆盖你所维护的一小批相关项目。如果更多，请拆开 pull request，并提交那些「如果只能留几个，你会留下的」。

A pull request that only fixes descriptions, recategorizes, or removes dead projects is not "adding entries." It should still touch only the entries that need that change.

只修正描述、调整分类或移除失效项目的 pull request 不算「新增条目」。它仍然只应改动确实需要这次修改的条目。

If you are updating your own entry, change only that entry's file.

如果是在更新你自己的条目，请只改那一条的文件。

## Chinese / 中文

`README.zh.md` mirrors `README.md`: the same entries, the same categories, the same order, with the prose in Chinese and the same links.

`README.zh.md` 与 `README.md` 对照：同样的条目、同样的分类、同样的顺序，正文为中文，链接相同。

**If you cannot write the Chinese translation, leave it for the maintainers.** Omit `description.zh` (and `license_line.zh` or `note.zh` if you have those) and say so in the pull request. A missing translation is our work, not a reason to bounce the entry. Until a maintainer adds it, the generator uses the English sentence in the Chinese card so the two READMEs do not drop the entry. Tags, `vectoree`, and `get_started` stay in the data file and are not shown on the card. A known Vectoree sentence already has a fixed `vectoree.zh` in the file; do not invent a different one.

**如果写不了中文翻译，就留给维护者。** 省略 `description.zh`（如果有 `license_line.zh` 或 `note.zh` 也一并省略），并在 pull request 里说明。缺翻译是我们的工作，不是退回这条的理由。维护者补上之前，生成器会在中文卡片里用英文句子，这样两个 README 都不会丢掉这条。标签、`vectoree` 和 `get_started` 留在数据文件里，不显示在卡片上。已知的 Vectoree 句子在文件里已有固定的 `vectoree.zh`，不要另写一句。

When you can write both, put `description.en` and `description.zh` in the same data file and run the generator once.

如果你能写两边，请把 `description.en` 和 `description.zh` 写在同一个数据文件里，然后运行一次生成器。

## Card format / 卡片格式

Category sections are `## Category Name`. Each template is a `### Name` card under exactly one category. The category is that `##` section and the YAML `category` field; it is not repeated on the card. Do not flatten a card into a one-line awesome-list bullet (`- [name](url) - description`). Do not invent a second heading level for groups inside a category.

分类是 `## 分类名`。每个模板是其下的一张 `### 名称` 卡片，且只出现在一个分类里。分类就是这个 `##` 小节，也是 YAML 里的 `category` 字段，不在卡片上再写一行。不要把卡片压成经典 awesome list 的一行链接（`- [名称](url) - 描述`）。不要在分类内部再发明一层分组标题。

Add a file at `data/templates/<slug>.yml`. The slug is the project name in lowercase, with every run of characters other than letters and digits turned into one hyphen: `Open WebUI` is `open-webui.yml`. To place the card at the end of its category, omit `order`. Entries that set `order` sort first, by that number; entries without it sort after them, by name.

在 `data/templates/<slug>.yml` 新增文件。slug 是项目名的小写，连续的非字母数字字符变成一个连字符：`Open WebUI` 就是 `open-webui.yml`。想把卡片放在该分类末尾，就不要写 `order`。写了 `order` 的条目按数字排在前面；没写的排在它们后面，再按名字。

Optional `added: YYYY-MM-DD` overrides the date used for **Recently Added** / **最近收录**. When omitted, the generator derives the date from git history (first `### Name` in `README.md`, else the commit that first added the YAML file). Do not backfill `added` on existing entries unless you are correcting a wrong date.

可选的 `added: YYYY-MM-DD` 会覆盖 **Recently Added** / **最近收录** 用的日期。省略时，生成器从 git 历史推导（`README.md` 里第一次出现 `### Name` 的提交，否则是首次加入该 YAML 文件的提交）。不要给已有条目批量补 `added`，除非在纠正错误日期。

```yaml
name: Project Name
category: Coding Agents
repo: owner/repo
description:
  en: One sentence on what the project does
  zh: 一句话说明这个项目做什么
tags:
  - AI
  - Functions
vectoree:
  en: Vectoree provides the backend for model serving and related agent capabilities.
  zh: Vectoree 提供模型服务及相关 Agent 能力的后端。
get_started: https://vectoree.ai/dashboard/templates
```

`repo` is `owner/repo`. Do not put the `based on` / `基于` ending inside `description`; the generator adds `based on [owner/repo](https://github.com/owner/repo).` and the Chinese `，基于 [owner/repo](https://github.com/owner/repo)。`. Quote a value that contains `: `.

`repo` 写成 `owner/repo`。不要把 `based on` / `基于` 写进 `description`；生成器会补上 `based on [owner/repo](https://github.com/owner/repo).` 和中文的 `，基于 [owner/repo](https://github.com/owner/repo)。`。值里如果有 `: `，请加引号。

A value that contains a colon plus a space must be quoted, or the file will not parse.

含有冒号加空格的值必须加引号，否则文件无法解析。

The generator writes cards in this shape. A card stays a `###` heading. It is not flattened into a one-line bullet. Keep reading it so you know what a reader sees. Do not paste this markdown into the README yourself.

生成器写出的卡片是下面的形状。卡片仍然是 `###` 标题，不会被压成一行链接。读一下，就知道读者会看到什么。不要自己把这段 Markdown 贴进 README。

```markdown
### Project Name

One sentence on what the project does based on [owner/repo](https://github.com/owner/repo).

---
```

The Chinese card in `README.zh.md` uses the same `###` project name and the same upstream link. The description is the same claim, in Chinese, and still ends by pointing at the upstream repository. The card does not print a category line, tags, a Vectoree sentence, or a Get started link.

`README.zh.md` 里的中文卡片使用相同的 `###` 项目名和相同的上游链接。描述是同一句话的中文，结尾同样指向上游仓库。卡片上不印分类、标签、Vectoree 那一句，或「开始使用」链接。

```markdown
### Project Name

一句话说明这个项目做什么，基于 [owner/repo](https://github.com/owner/repo)。

---
```

Notes on the fields / 关于各字段：

- **Description.** One sentence on what the project does, with no superlatives or marketing. Check all claims against the source. Every entry requires `repo`, the project's own GitHub address in `owner/repo` form. / **描述。** 用一句话说明项目做什么，不用最高级或营销用语。对照源码核实所有描述。每条必填 `repo`，格式为项目自身的 GitHub 地址 `owner/repo`。
- **Vectoree edition (maintainers only).** Omit `edition` for ordinary submissions. For a published edition, set `edition.slug` to the verified path segment after `https://vectoree.ai/templates/`, `edition.order` to a positive integer, and `edition.task.en` and `edition.task.zh` to short task labels. These fields populate the optional Vectoree section only. The generator adds referral parameters for the language and template. / **Vectoree 适配版（仅维护者填写）。** 普通投稿省略 `edition`。已发布的适配版填写 `edition.slug`（核实过的官网详情页 `/templates/` 后的路径名）、`edition.order`（正整数）及简短的任务说明 `edition.task.en` 和 `edition.task.zh`。这些字段只用于可选的 Vectoree 适配区，生成器会给详情链接加上区分语言和模板的来源参数。
- **A second paragraph** is only for a fact the reader needs with the description: the license line (`license_line`), or a short maintenance caveat such as a developer-preview warning that the upstream README itself states (`note`). When that field is set, the paragraph sits between the description and `---`. It is not a place for a pitch. / **第二段**只用于和描述放在一起、读者需要知道的事实：许可证一行（`license_line`），或上游 README 自己写明的简短维护说明（`note`，例如开发者预览、会有破坏兼容性的变更）。设置了该字段时，这一段写在描述和 `---` 之间。这里不是写宣传语的地方。
- **Category.** Exactly one name from the list below, identical to the `##` heading the card sits under. The Chinese heading is filled from that table. Category stays the YAML `category` field and the section heading. It is not repeated on the card. / **分类。** 必须是下面列表中的一个名字，与卡片所在的 `##` 标题完全一致。中文标题由那张表填上。分类仍是 YAML 的 `category` 字段和小节标题，不在卡片上重复。
- **Tags.** Required in the YAML. `AI`, plus `Auth`, `Database`, `Storage`, or `Functions` only when that capability is part of how the template is wired. Do not invent new tag names in a submission; ask a maintainer if none of these fit. Tags stay in the data file and are not shown on the card. / **标签。** YAML 里仍然必填。写上 `AI`，仅当模板确实接了身份认证、数据库、存储或函数时，再加 `Auth`、`Database`、`Storage` 或 `Functions`。投稿时不要自造标签名；如果这些都不合适，请询问维护者。标签留在数据文件里，不显示在卡片上。
- **Vectoree sentence.** Required in the YAML as `vectoree`, and not shown on the card. State the backend capabilities this template actually uses. The usual sentence is `Vectoree provides the backend for model serving and related agent capabilities.` Name authentication, database, storage, or search only when the template uses them. If `vectoree.zh` is omitted and the English sentence is one of the known sentences, validation accepts that. An English sentence that is not one of those still needs `vectoree.zh` in the file. / **Vectoree 那一句。** YAML 里的 `vectoree` 仍然必填，不显示在卡片上。写这个模板实际用到的后端能力。常用的一句是 `Vectoree provides the backend for model serving and related agent capabilities.` 只有模板确实用到身份认证、数据库、存储或搜索时，才点出它们。如果省略了 `vectoree.zh`，而英文句子是已知的一句，校验会通过。不在那些句子里的英文，文件里仍要写 `vectoree.zh`。
- **Get started.** Required in the YAML as `get_started`. Keep this URL: `https://vectoree.ai/dashboard/templates`. It is not shown on the card. The About Vectoree footer links the official starter docs and the dashboard. / **开始使用。** YAML 里的 `get_started` 仍然必填。保留这个地址：`https://vectoree.ai/dashboard/templates`。它不显示在卡片上。页脚「关于 Vectoree」链到官方入门文档和控制台。
- End the card with `---`. The generator does this. / 卡片以 `---` 结束。生成器会写上。

Add the category to the Contents list only if you are adding a category, which maintainers do, not submissions. A category with no entries is left out of the generated Contents. The generator prints each Contents / 目录 line with that category's entry count. **Recently Added** / **最近收录** and **Related lists** / **相关列表** are also generated — do not hand-edit them in the README.

只有在新增分类时才改目录，而新增分类是维护者的事，不是投稿的事。没有条目的分类不会出现在生成的目录里。生成器会在 Contents / 目录每一行带上该类目的条目数。**Recently Added** / **最近收录** 和 **Related lists** / **相关列表** 也由生成器写出——不要在 README 里手改。

## Categories / 分类

Use these names. English heading in `README.md`, Chinese heading in `README.zh.md`. The `category` field is the English heading.

使用这些名字。`README.md` 用英文标题，`README.zh.md` 用中文标题。`category` 字段填英文标题。

| English heading | 中文标题 |
| --- | --- |
| Coding Agents | 编程 Agent |
| Coding Agent Workspaces | 编程 Agent 工作台 |
| Desktop Cowork | 桌面协作 |
| Personal Assistants | 个人助手 |
| Chat and Web UI | 对话与 Web 界面 |
| Agent Platforms | Agent 平台 |
| Workflow and Automation | 工作流与自动化 |
| RAG and Knowledge | RAG 与知识库 |
| Research and Briefing | 研究与简报 |
| Browser Agents | 浏览器 Agent |
| Voice | 语音 |
| Video and Media | 视频与媒体 |
| Design and Office | 设计与办公 |
| Team Workspaces | 团队工作区 |
| Model Gateways | 模型网关 |
| Finance and Trading | 金融与交易 |
| Education | 教育 |
| Security | 安全 |
| Career | 职业 |
| Social and Scheduling | 社交与排期 |
| General Agents | 通用 Agent |
| Getting Started | 入门 |

`Getting Started` is for the official Vectoree starter, not a shelf for other projects. It is the last category section, after General Agents.

`入门` 只放 Vectoree 官方入门模板，不是给其他项目用的架子。它是最后一个分类小节，排在通用 Agent 之后。

## License line / 许可证一行

Most cards do not have a license line. Omit `license_line`.

大多数卡片没有许可证一行。不要写 `license_line`。

Write `license_line` only when the upstream license is **not** plain MIT or Apache-2.0. The English value is the sentence the card shows, such as `Upstream license is AGPL-3.0.`

仅当上游许可证**不是**普通的 MIT 或 Apache-2.0 时，才写 `license_line`。英文值就是卡片上的那一句，例如 `Upstream license is AGPL-3.0.`

- Dual **MIT OR Apache-2.0** gets no license line. / **MIT OR Apache-2.0** 双许可不写许可证一行。
- Plain MIT gets no license line. Plain Apache-2.0 gets no license line. / 普通 MIT 不写。普通 Apache-2.0 不写。
- A different license (GPL, AGPL, a fair-code or sustainable-use license, a custom license, Apache-2.0 with extra restrictions) gets one line naming it. / 其他许可证（GPL、AGPL、fair-code 或 sustainable-use、自定义协议、带有额外限制的 Apache-2.0）用一行点名。
- Mixed licenses get one line that says which part is which, for example a MIT core and a separately licensed `ee/` directory. / 混合许可证用一行说明哪一部分是哪一种，例如核心为 MIT、`ee/` 目录另行授权。
- Vendored third-party license files do not change a plain MIT or Apache-2.0 project license. Do not add a license line because a dependency shipped its own `LICENSE`. / 随仓库带上的第三方许可证文件，不改变一个普通 MIT 或 Apache-2.0 项目的许可证。不要因为某个依赖自带了 `LICENSE` 就加一行。

The format check rejects a `license_line` whose text is only plain MIT, plain Apache-2.0, or MIT OR Apache-2.0. Whether a vendored notice deserves a line is still a maintainer's read of the upstream license, not something the check decides by counting LICENSE files.

格式检查会拒绝正文只是普通 MIT、普通 Apache-2.0 或 MIT OR Apache-2.0 的 `license_line`。随仓库带上的第三方声明值不值得单独一行，仍由维护者阅读上游许可证来判断，不是靠数 LICENSE 文件。

<a id="decay-scan"></a>

## Decay scan / 失效扫描

A weekly workflow, [`.github/workflows/decay-scan.yml`](.github/workflows/decay-scan.yml), checks each listed upstream repository. The schedule is Mondays at 06:17 UTC. It can also be run by hand (`workflow_dispatch`).

每周工作流 [`.github/workflows/decay-scan.yml`](.github/workflows/decay-scan.yml) 检查每个列出来的上游仓库。时间是每周一 06:17 UTC。也可以手动运行（`workflow_dispatch`）。

It flags three cases:

它标出三种情况：

- **Gone.** The repository returns 404 or has been removed. / **消失。** 仓库返回 404 或已被删除。
- **Archived.** The repository is archived. / **已归档。** 仓库已归档。
- **Dormant.** No push to the default branch in 12 months (365 days). The scan uses GitHub's push timestamp of the commit at the tip of the default branch. When that timestamp is missing, it uses the committer date of that commit and says so in the issue. / **长期停更。** 默认分支 12 个月（365 天）没有 push。扫描使用默认分支顶端那次提交的 push 时间。如果没有这个时间，就用该提交的 committer 日期，并在 issue 里写明。

Entries with no `repo` are not scanned.

没有 `repo` 的条目不扫描。

The scan opens one issue titled `Decay scan: entries that need review`, or updates that issue if it is already open. It does not close the issue. Closing it is a maintainer action after review. If the scan cannot check more than a small share of the repositories, it leaves the open issue as it is, so a partial run does not wipe unreviewed findings.

扫描会开一个标题为 `Decay scan: entries that need review` 的 issue；如果它还开着，就更新它。扫描不会关闭这个 issue。关闭是维护者复核之后的动作。如果扫描有一小部分以上的仓库没能检查，它就不改已经开着的 issue，避免一次不完整的运行抹掉还没复核的结果。

The scan never deletes or edits list entries, data files, or READMEs. It uses the default `GITHUB_TOKEN` with permission to read this repository and write issues on this repository only. It cannot push, and it cannot merge.

扫描从不删除或修改列表条目、数据文件或 README。它使用默认的 `GITHUB_TOKEN`，权限是读取本仓库、并且只在本仓库写 issue。它不能 push，也不能合并。

A maintainer who agrees with a finding removes the entry in a pull request: delete the YAML file, run the generator, and do not touch unrelated files.

维护者如果同意某条发现，就用 pull request 移除：删掉那个 YAML 文件，运行生成器，不要动无关的文件。

## Removing and updating / 移除与更新

Pull requests that fix a description, move an entry to the category that fits, or remove a dead project are welcome. Link the evidence: the repository is gone, archived, or has had no push to the default branch in 12 months (365 days).

欢迎修正描述、把条目挪到合适的分类，或移除失效项目的 pull request。请附上依据：仓库已经消失、已经归档，或默认分支已经 12 个月（365 天）没有 push。

Removal happens after review. Do not delete an entry only because a newer project exists. That case is the duplicate rule above. The decay scan does not remove anything by itself.

移除发生在复核之后。不要仅仅因为出现了一个更新的项目就删掉条目。那种情况适用上面的重复项目规则。失效扫描自己不会移除任何条目。

## Badge / 徽章

A listed project may show a badge in its own README that points here. This is optional and has no effect on whether the project stays listed.

已收录的项目可以在自己的 README 里放一枚指向这里的徽章。这是可选的，不影响它是否继续留在列表上。

```markdown
[![Listed on Awesome AI Agent Templates](https://img.shields.io/badge/listed%20on-awesome%20ai%20agent%20templates-blue)](https://github.com/VectoreeAI/awesome-ai-agents-templates)
```

## Reporting a problem / 报告问题

Use the issue templates:

使用 issue 模板：

- Propose a new template. / 提议一个新模板。
- Report a list problem, including a dead, archived, or wrong entry. / 报告列表问题，包括失效、已归档或写错的条目。

The weekly decay scan may already have an open issue for repositories that are gone, archived, or dormant. That issue is a queue for review. It does not remove the entry. A pull request still does the removal.

每周的失效扫描可能已经为消失、已归档或长期停更的仓库开了一个 issue。那个 issue 是待复核的队列。它不会移除条目。移除仍然要靠 pull request。

For a change you already know how to make, a pull request is the better path. Read this file first.

如果你已经知道该怎么改，直接提 pull request 更合适。请先阅读本文件。
