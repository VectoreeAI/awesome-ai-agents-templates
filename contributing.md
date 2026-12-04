# Contributing / 贡献指南

Thanks for helping maintain this list. / 感谢帮忙维护这个列表。

This file is the maintenance guide for [Awesome AI Agent Templates](README.md) ([中文](README.zh.md)). It covers what gets listed, how a card is written, and how a pull request should be shaped. The two READMEs are the list. Edit them in the pull request; there is no separate data file and no generated copy.

本文件是 [Awesome AI Agent Templates](README.md)（[中文](README.zh.md)）的维护说明。它规定什么项目可以收录、卡片如何书写，以及 pull request 应该长什么样。两份 README 就是列表本身。请在 pull request 里直接修改它们；没有单独的数据文件，也没有生成稿。

## What this list is / 这个列表是什么

A curated collection of AI agent templates for developers. Each entry is a card: the project name, one sentence on what it does, the category, tags, and how it connects to Vectoree.

面向开发者精选的 AI Agent 模板。每条都是一张卡片：项目名、一句话说明它做什么、分类、标签，以及它如何接入 Vectoree。

Being listed means the entry met the rules below. It is not a quality ranking, and it is not a security review. Plenty of good software will never appear here, and a slot here proves nothing beyond those rules. We are not interested in being the judge of whose project is better in the abstract. The rules exist so that a developer who opens a category can trust the sentence and find a project people actually use.

收录只说明它符合下面的规则。这不是质量排名，也不是安全审查。很多优秀的软件永远不会出现在这里，而出现在这里也只说明它符合这些规则，不说明别的。我们无意充当「谁的项目更好」的裁判。这些规则只为一件事：让打开某个分类的开发者能够相信那句话，并找到一个真有人在用的项目。

A listing is not permanent. Repositories that are gone, archived, or long dormant are removed after a maintainer reviews them.

收录不是永久的。仓库消失、已归档或长期停更的条目，由维护者复核后移除。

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
6. The pull request does not edit unrelated entries. / pull request 没有改动与它无关的条目。

Community pull requests that add entries, fix descriptions, move a project to a better category, or remove a dead project are all welcome.

欢迎社区 pull request 新增条目、修正描述、把项目调整到更合适的分类，或移除已经失效的项目。

## One pull request, at most three new entries / 一个 pull request 最多新增三条

A pull request that adds entries may include **at most three new entries**, and it must not edit unrelated entries.

新增条目的 pull request **最多包含三条新条目**，并且不得修改与它无关的条目。

Reading a submission means opening that repository and checking the sentence against it. That work is per entry. A pull request that adds a large batch is many submissions in one coat, and the honest result is that none of them get read properly. Three is enough for a small set of related projects you maintain. If you have more, split the pull request, and send the ones you would keep if you could only keep a few.

阅读一份投稿意味着打开那个仓库，把描述对照进去核对。这是逐条的工作。一次塞进一大批，等于很多份投稿套了一件外衣，诚实的结果是没有一条会被认真读完。三条足够覆盖你所维护的一小批相关项目。如果更多，请拆开 pull request，并提交那些「如果只能留几个，你会留下的」。

A pull request that only fixes descriptions, recategorizes, or removes dead projects is not "adding entries." It should still touch only the entries that need that change.

只修正描述、调整分类或移除失效项目的 pull request 不算「新增条目」。它仍然只应改动确实需要这次修改的条目。

If you are updating your own entry, change only that entry.

如果是在更新你自己的条目，请只改那一条。

## Chinese / 中文

`README.zh.md` mirrors `README.md`: the same entries, the same categories, the same order, with the prose in Chinese and the same links.

`README.zh.md` 与 `README.md` 对照：同样的条目、同样的分类、同样的顺序，正文为中文，链接相同。

**If you cannot write the Chinese translation, leave it for the maintainers.** Say so in the pull request. A missing translation is our work, not a reason to bounce the entry. Maintainers add the Chinese card so the two files do not stay out of sync on `main`.

**如果写不了中文翻译，就留给维护者。** 在 pull request 里说明即可。缺翻译是我们的工作，不是退回这条的理由。维护者会补上中文卡片，使两个文件在 `main` 上不会一直对不齐。

When you can write both, update both files in the same pull request.

如果你能写两边，请在同一个 pull request 里同时更新两个文件。

## Card format / 卡片格式

Category sections are `## Category Name`. Each template is a `### Name` card under exactly one category. Do not flatten a card into a one-line awesome-list bullet. Do not invent a second heading level for groups inside a category.

分类是 `## 分类名`。每个模板是其下的一张 `### 名称` 卡片，且只出现在一个分类里。不要把卡片压成经典 awesome list 的一行链接。不要在分类内部再发明一层分组标题。

New cards use this shape. Keep the blank lines.

新卡片使用下面的形状。保留空行。

```markdown
### Project Name

One sentence on what the project does, ending with based on [owner/repo](https://github.com/owner/repo).

- Category: Coding Agents
- Tags: AI · Functions

Vectoree provides the backend for model serving and related agent capabilities.

Get started: [View Templates on Vectoree](https://vectoree.ai/dashboard/templates)

---
```

The Chinese card in `README.zh.md` uses the same project name as the `###` heading, the same links, the same Get started URL, and the Chinese category name. The description is the same claim, in Chinese, and still ends by pointing at the upstream repository.

`README.zh.md` 里的中文卡片使用相同的 `###` 项目名、相同的链接、相同的「开始使用」地址，以及中文分类名。描述是同一句话的中文，结尾同样指向上游仓库。

```markdown
### Project Name

一句话说明这个项目做什么，基于 [owner/repo](https://github.com/owner/repo)。

- 分类：编程 Agent
- 标签：AI · 函数

Vectoree 提供模型服务及相关 Agent 能力的后端。

开始使用：[在 Vectoree 上查看模板](https://vectoree.ai/dashboard/templates)

---
```

Notes on the fields / 关于各字段：

- **Description.** One sentence. What the project does. No superlatives, no marketing. The upstream link is the project's own GitHub address, written as `[owner/repo](https://github.com/owner/repo)`. The official Vectoree starter is the exception already on the list: it links the Vectoree docs instead of an upstream repository. Match the sentence to the source, including numbers. / **描述。** 一句话。说明项目做什么。不用最高级，不用营销用语。上游链接是项目自己的 GitHub 地址，写成 `[owner/repo](https://github.com/owner/repo)`。列表里已有的 Vectoree 官方入门模板是例外：它链的是 Vectoree 文档，而不是上游仓库。句子要与源码一致，包括数字。
- **A second paragraph** is only for a fact the reader needs before the category line: the license line below, or a short maintenance caveat such as a developer-preview warning that the upstream README itself states. It is not a place for a pitch. / **第二段**只用于分类行之前读者需要知道的事实：下面的许可证一行，或上游 README 自己写明的简短维护说明（例如开发者预览、会有破坏兼容性的变更）。这里不是写宣传语的地方。
- **Category.** Exactly one name from the list below, identical to the `##` heading. / **分类。** 必须是下面列表中的一个名字，与 `##` 标题完全一致。
- **Tags.** `AI`, plus `Auth`, `Database`, `Storage`, or `Functions` only when that capability is part of how the template is wired. Do not invent new tag names in a submission; ask a maintainer if none of these fit. / **标签。** 写上 `AI`，仅当模板确实接了身份认证、数据库、存储或函数时，再加 `Auth`、`Database`、`Storage` 或 `Functions`。投稿时不要自造标签名；如果这些都不合适，请询问维护者。
- **Vectoree sentence.** State the backend capabilities this template actually uses. The usual sentence is `Vectoree provides the backend for model serving and related agent capabilities.` Name authentication, database, storage, or search only when the card's template uses them. / **Vectoree 那一句。** 写这个模板实际用到的后端能力。常用的一句是 `Vectoree provides the backend for model serving and related agent capabilities.` 只有模板确实用到身份认证、数据库、存储或搜索时，才点出它们。
- **Get started.** Keep the existing call to action and this URL: `https://vectoree.ai/dashboard/templates`. / **开始使用。** 保留现有的行动号召和这个地址：`https://vectoree.ai/dashboard/templates`。
- End the card with `---`. / 卡片以 `---` 结束。

Put the new card at the end of its category, in both files when you are writing both. Add the category to the Contents list only if you are adding a category, which maintainers do, not submissions.

新卡片放在该分类的末尾；如果你两边都写，两个文件都放。只有在新增分类时才改目录，而新增分类是维护者的事，不是投稿的事。

## Categories / 分类

Use these names. English heading in `README.md`, Chinese heading in `README.zh.md`.

使用这些名字。`README.md` 用英文标题，`README.zh.md` 用中文标题。

| English heading | 中文标题 |
| --- | --- |
| Getting Started | 入门 |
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

`Getting Started` is for the official Vectoree starter, not a shelf for other projects.

`入门` 只放 Vectoree 官方入门模板，不是给其他项目用的架子。

## License line / 许可证一行

Most cards do not have a license line.

大多数卡片没有许可证一行。

Write `Upstream license is …` only when the upstream license is **not** plain MIT or Apache-2.0.

仅当上游许可证**不是**普通的 MIT 或 Apache-2.0 时，才写 `Upstream license is …`。

- Dual **MIT OR Apache-2.0** gets no license line. / **MIT OR Apache-2.0** 双许可不写许可证一行。
- Plain MIT gets no license line. Plain Apache-2.0 gets no license line. / 普通 MIT 不写。普通 Apache-2.0 不写。
- A different license (GPL, AGPL, a fair-code or sustainable-use license, a custom license, Apache-2.0 with extra restrictions) gets one line naming it. / 其他许可证（GPL、AGPL、fair-code 或 sustainable-use、自定义协议、带有额外限制的 Apache-2.0）用一行点名。
- Mixed licenses get one `Upstream license is …` line that says which part is which, for example a MIT core and a separately licensed `ee/` directory. / 混合许可证用一行 `Upstream license is …` 说明哪一部分是哪一种，例如核心为 MIT、`ee/` 目录另行授权。
- Vendored third-party license files do not change a plain MIT or Apache-2.0 project license. Do not add a license line because a dependency shipped its own `LICENSE`. / 随仓库带上的第三方许可证文件，不改变一个普通 MIT 或 Apache-2.0 项目的许可证。不要因为某个依赖自带了 `LICENSE` 就加一行。

## Removing and updating / 移除与更新

Pull requests that fix a description, move an entry to the category that fits, or remove a dead project are welcome. Link the evidence: the repository is gone, archived, or has been left untouched long enough that it should not stay on a list of projects people use.

欢迎修正描述、把条目挪到合适的分类，或移除失效项目的 pull request。请附上依据：仓库已经消失、已经归档，或已经久未更新，不该继续留在「人们在用的项目」这份列表上。

Removal happens after review. Do not delete an entry only because a newer project exists. That case is the duplicate rule above.

移除发生在复核之后。不要仅仅因为出现了一个更新的项目就删掉条目。那种情况适用上面的重复项目规则。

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

For a change you already know how to make, a pull request is the better path. Read this file first.

如果你已经知道该怎么改，直接提 pull request 更合适。请先阅读本文件。
