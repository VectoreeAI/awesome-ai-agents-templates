# Awesome AI Agent Templates

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub stars](https://img.shields.io/github/stars/VectoreeAI/awesome-ai-agents-templates?style=social)](https://github.com/VectoreeAI/awesome-ai-agents-templates/stargazers)
[![License: MIT](https://img.shields.io/github/license/VectoreeAI/awesome-ai-agents-templates)](https://github.com/VectoreeAI/awesome-ai-agents-templates/blob/main/LICENSE)
[![Projects](https://img.shields.io/badge/projects-125-blue)](#templates)

[![Awesome AI Agent Templates](assets/banner-en.png)](#templates)

English | [中文](README.zh.md)

[Browse 125 AI agent projects across 22 categories](#templates), from coding and research to document Q&A and video.

**Start with one of 6 Vectoree templates** or explore the original source code.

| I want to… | Vectoree edition | Upstream source |
| --- | --- | --- |
| Build a chat app with sign-in | [Vectoree Starter](https://vectoree.ai/templates/vectoree-starter?utm_source=github&utm_medium=referral&utm_campaign=awesome_ai_agents&utm_content=readme_en_vectoree-starter) | [VectoreeAI/vectoree-starter](https://github.com/VectoreeAI/vectoree-starter) |
| Answer questions using your documents | [RAGFlow](https://vectoree.ai/templates/ragflow?utm_source=github&utm_medium=referral&utm_campaign=awesome_ai_agents&utm_content=readme_en_ragflow) | [infiniflow/ragflow](https://github.com/infiniflow/ragflow) |
| Run a multi-step research project | [DeerFlow](https://vectoree.ai/templates/deer-flow?utm_source=github&utm_medium=referral&utm_campaign=awesome_ai_agents&utm_content=readme_en_deer-flow) | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) |
| Self-host a chat interface | [LibreChat](https://vectoree.ai/templates/librechat?utm_source=github&utm_medium=referral&utm_campaign=awesome_ai_agents&utm_content=readme_en_librechat) | [danny-avila/LibreChat](https://github.com/danny-avila/LibreChat) |
| Create an AI tutoring workspace | [DeepTutor](https://vectoree.ai/templates/deeptutor?utm_source=github&utm_medium=referral&utm_campaign=awesome_ai_agents&utm_content=readme_en_deeptutor) | [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) |
| Build an agent in a visual editor | [Coze Studio](https://vectoree.ai/templates/coze-studio?utm_source=github&utm_medium=referral&utm_campaign=awesome_ai_agents&utm_content=readme_en_coze-studio) | [coze-dev/coze-studio](https://github.com/coze-dev/coze-studio) |

<details>
<summary>Run Vectoree Starter locally</summary>

You'll need Git, Node.js 20+ and a Vectoree account with a project.

```sh
git clone https://github.com/VectoreeAI/vectoree-starter.git
cd vectoree-starter
npm install
npm run dev
```

1. Open `http://127.0.0.1:5173`, sign in to Vectoree and select **Link** for your project.
2. Sign up or sign in to the local app. Ask `What is 12 × 7?` and look for `84` in the reply.

</details>

[Connect a template with Cursor, Claude Code or Codex](https://docs.vectoree.ai/templates) · [Compare RAG tools](#rag-and-knowledge)

Coding agent and MCP examples: [T3 Code](#t3-code) · [next-ai-draw-io](#next-ai-draw-io) · [Activepieces](#activepieces)

A listing is not a security review. Read the upstream repository before you deploy one.

<details>
<summary>What it takes to be listed</summary>

An entry is added when the project is real, maintained, working code that people already recognize and use, the one-line description matches the upstream source, and the category matches what the project actually does. Being listed is not a quality ranking and is not permanent. Repositories that are gone, archived, or long dormant are removed after review.

The full rules, card format, and categories are in [contributing.md](contributing.md).

</details>

## Recently Added

- [Handy](#handy) · 2026-12-16
- [Meetily](#meetily) · 2026-12-16
- [Podcastfy](#podcastfy) · 2026-12-16
- [Data Formulator](#data-formulator) · 2026-12-15
- [Presenton](#presenton) · 2026-12-15
- [TrendRadar](#trendradar) · 2026-12-15
- [AiToEarn](#aitoearn) · 2026-12-11
- [Onlook](#onlook) · 2026-12-11

<a id="templates"></a>

## Contents

- [Coding Agents](#coding-agents) (21)
- [Coding Agent Workspaces](#coding-agent-workspaces) (5)
- [Desktop Cowork](#desktop-cowork) (8)
- [Personal Assistants](#personal-assistants) (14)
- [Chat and Web UI](#chat-and-web-ui) (8)
- [Agent Platforms](#agent-platforms) (10)
- [Workflow and Automation](#workflow-and-automation) (3)
- [RAG and Knowledge](#rag-and-knowledge) (9)
- [Research and Briefing](#research-and-briefing) (4)
- [Browser Agents](#browser-agents) (4)
- [Voice](#voice) (5)
- [Video and Media](#video-and-media) (6)
- [Design and Office](#design-and-office) (6)
- [Team Workspaces](#team-workspaces) (6)
- [Model Gateways](#model-gateways) (2)
- [Finance and Trading](#finance-and-trading) (3)
- [Education](#education) (3)
- [Security](#security) (1)
- [Career](#career) (1)
- [Social and Scheduling](#social-and-scheduling) (2)
- [General Agents](#general-agents) (3)
- [Getting Started](#getting-started) (1)

## Coding Agents

### OpenHands

Self-hosted AI-driven development agent based on [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands).

---

### Open Interpreter

Local coding agent for open models based on [openinterpreter/openinterpreter](https://github.com/openinterpreter/openinterpreter).

---

### OpenCode

Open-source coding agent based on [anomalyco/opencode](https://github.com/anomalyco/opencode).

---

### goose

Extensible open-source AI agent that can install, execute, edit, and test with any LLM based on [aaif-goose/goose](https://github.com/aaif-goose/goose).

---

### Cline

Autonomous coding agent as an SDK, IDE extension, and CLI based on [cline/cline](https://github.com/cline/cline).

---

### bolt.diy

Prompt-to-full-stack web app builder using any LLM based on [stackblitz-labs/bolt.diy](https://github.com/stackblitz-labs/bolt.diy).

---

### Codex

OpenAI's coding agent that runs in your terminal based on [openai/codex](https://github.com/openai/codex).

---

### Pi

Installable coding agent CLI/TUI based on [earendil-works/pi](https://github.com/earendil-works/pi).

---

### Gemini CLI

Google's official terminal coding agent based on [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli).

---

### Qwen Code

Qwen's official terminal coding agent based on [QwenLM/qwen-code](https://github.com/QwenLM/qwen-code).

---

### Kilo Code

All-in-one open-source coding agent platform based on [Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode).

---

### ChatDev

Multi-agent software development platform based on [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev).

---

### Continue

Open-source coding agent for VS Code, JetBrains, CLI, and CI based on [continuedev/continue](https://github.com/continuedev/continue).

---

### ZCode

Z.ai's official coding agent for terminal, desktop and browser based on [zai-org/ZCode](https://github.com/zai-org/ZCode).

---

### Kimi Code

Moonshot AI's official terminal coding agent based on [MoonshotAI/kimi-code](https://github.com/MoonshotAI/kimi-code).

---

### Codewhale

Rust terminal coding agent that works with any model and can split work across multiple agents based on [codewhale-hq/Codewhale](https://github.com/codewhale-hq/Codewhale).

---

### MiMo Code

Xiaomi's official coding agent CLI based on [XiaomiMiMo/MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code).

---

### ThinkRail

JetBrains' agentic IDE that gets better every time you use it based on [JetBrains/thinkrail](https://github.com/JetBrains/thinkrail).

---

### jcode

High-performance Rust coding agent harness built for heavy multi-agent development workflows based on [1jehuang/jcode](https://github.com/1jehuang/jcode).

---

### Archon

Open-source harness builder that makes AI coding deterministic and repeatable based on [coleam00/Archon](https://github.com/coleam00/Archon).

---

### Craft Anything

Open-source clean-room studio that studies a website, app, or game and has a coding agent rebuild it, then checks the result against the original based on [storytold/craft-anything](https://github.com/storytold/craft-anything).

---

## Coding Agent Workspaces

### Orca

Coding-agent fleet workspace for desktop, mobile, and remote runtime based on [stablyai/orca](https://github.com/stablyai/orca).

---

### Paseo

Desktop and mobile workspace for orchestrating multiple coding agents based on [getpaseo/paseo](https://github.com/getpaseo/paseo).

Upstream license is Apache-2.0; third-party components retain their own licenses.

---

### OpenChamber

Agentic development workspace built on OpenCode across desktop, web, VS Code and mobile, with review and release flows based on [openchamber/openchamber](https://github.com/openchamber/openchamber).

---

### herdr

Terminal runtime for coding agents: a Rust binary that hosts Claude Code, Codex, and OpenCode sessions with split panes, disconnect recovery, and multi-machine support based on [herdrdev/herdr](https://github.com/herdrdev/herdr).

---

### T3 Code

Open-source coding-agent control plane that runs Claude Code, Codex, OpenCode, and Pi locally while sharing threads and remote command approvals across desktop, mobile, and web based on [pingdotgg/t3code](https://github.com/pingdotgg/t3code).

---

## Desktop Cowork

### Eigent

Open-source Cowork desktop with a multi-agent workforce based on [eigent-ai/eigent](https://github.com/eigent-ai/eigent).

---

### MindsHub

Unified knowledge-work / Cowork workspace for open-source models based on [mindsdb/mindshub](https://github.com/mindsdb/mindshub).

---

### AionUi

Desktop Cowork workspace that manages OpenClaw, Hermes, Claude Code, Codex, and 20+ other CLI agents from one interface based on [iOfficeAI/AionUi](https://github.com/iOfficeAI/AionUi).

---

### OpenBot

CopilotKit's self-hosted AI coworker workspace, with a desktop installer and Kubernetes deploy option based on [CopilotKit/OpenBot](https://github.com/CopilotKit/OpenBot).

---

### OpenWork

Open-source Claude Cowork alternative built on OpenCode, based on [different-ai/openwork](https://github.com/different-ai/openwork).

Upstream license is mixed: MIT for the desktop app, with a source-available commercial license for the `ee/` directory.

---

### cc-switch

Cross-platform desktop all-in-one assistant for Claude Code, Codex, OpenCode, DeepSeek Harness, and more, including provider and skills management based on [farion1231/cc-switch](https://github.com/farion1231/cc-switch).

---

### OpenWorker

Desktop AI coworker app that researches, writes, and reviews code on your machine, with approvals, sandboxing, and Slack or MCP integrations based on [andrewyng/openworker](https://github.com/andrewyng/openworker).

---

### Munder Difflin

Desktop app that runs a visual AI office on your computer, where you assign each agent a role and model, reuse existing Claude Code, Codex, Gemini CLI, OpenCode or Pi subscriptions, and have an orchestrator named Michael dispatch work based on [HarnessMD/munder-difflin](https://github.com/HarnessMD/munder-difflin).

---

## Personal Assistants

### nanobot

Lightweight open-source personal agent based on [HKUDS/nanobot](https://github.com/HKUDS/nanobot).

---

### Hermes Agent

Self-improving personal agent with multi-channel gateway, cron, and memory based on [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent).

---

### Agent Zero

Personal agent with a full Linux desktop sandbox based on [agent0ai/agent-zero](https://github.com/agent0ai/agent-zero).

---

### OpenClaw

Multi-channel personal AI assistant with a local gateway for WhatsApp, Telegram, Slack, and Discord based on [openclaw/openclaw](https://github.com/openclaw/openclaw).

---

### AstrBot

Agent platform bridging QQ, WeChat Work, Feishu, DingTalk, Telegram, and more based on [AstrBotDevs/AstrBot](https://github.com/AstrBotDevs/AstrBot).

Upstream license is AGPL-3.0.

---

### CowAgent

Open-source personal AI assistant and agent harness with memory, skills, and multi-channel access based on [zhayujie/CowAgent](https://github.com/zhayujie/CowAgent).

---

### QwenPaw

Personal AI assistant that can be deployed locally or in the cloud and connects to multiple chat apps based on [agentscope-ai/QwenPaw](https://github.com/agentscope-ai/QwenPaw).

---

### Nod

n8n Labs' personal agent with its own computer and browser that gets tasks done on real websites (research preview) based on [n8n-io/nod](https://github.com/n8n-io/nod).

---

### ZeroClaw

Lightweight Rust single-binary personal AI assistant runtime supporting 30+ channels based on [zeroclaw-labs/zeroclaw](https://github.com/zeroclaw-labs/zeroclaw).

---

### Cindy

Out-of-the-box personal agent that syncs across computer and phone and can remotely operate the desktop based on [makecindy/cindy](https://github.com/makecindy/cindy).

---

### OpenHuman

Rust personal agent runtime with desktop, terminal and headless server modes (early beta) based on [tinyhumansai/openhuman](https://github.com/tinyhumansai/openhuman).

Upstream license is GPL-3.0.

---

### Leon

Open-source personal assistant based on [leon-ai/leon](https://github.com/leon-ai/leon).

---

### Mika

On-device AI agent for Android that operates apps and the web to get things done based on [wangzan101/Mika](https://github.com/wangzan101/Mika).

---

### NanoClaw

Self-hosted always-on personal assistant that runs each agent in its own container and talks over Slack, Telegram, Discord, and WhatsApp based on [nanocoai/nanoclaw](https://github.com/nanocoai/nanoclaw).

---

## Chat and Web UI

### LibreChat

Self-hosted chat interface for multiple model providers based on [danny-avila/LibreChat](https://github.com/danny-avila/LibreChat).

---

### Open WebUI

Self-hosted user-friendly AI chat interface (Ollama / OpenAI-compatible) based on [open-webui/open-webui](https://github.com/open-webui/open-webui).

Upstream license is custom with branding restrictions.

---

### Odysseus

Self-hosted AI workspace based on [odysseus-dev/odysseus](https://github.com/odysseus-dev/odysseus).

Upstream license is AGPL-3.0.

---

### Cherry Studio

Desktop AI workspace for models, agents, and productivity based on [CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio).

Upstream license is AGPL-3.0.

---

### Octop

Self-hosted multi-user, multi-agent assistant from Tencent Cloud based on [TencentCloud/Octop](https://github.com/TencentCloud/Octop).

---

### NextChat

Cross-platform AI chat assistant for web, desktop, and mobile based on [ChatGPTNextWeb/NextChat](https://github.com/ChatGPTNextWeb/NextChat).

---

### Jan

Open-source ChatGPT alternative that runs 100% offline on your computer based on [janhq/jan](https://github.com/janhq/jan).

Upstream license is Apache-2.0; attribution is requested in user-facing documentation.

---

### OpenMausBot

Open-source chat app of AI agent bots that run local Claude or Codex, each with its own model, computer, and approval before actions based on [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot).

Upstream license is mixed: Apache-2.0 for the core, with the OpenMausBot Enterprise License for the `enterprise/` directory.

---

## Agent Platforms

### Coze Studio

Visual development environment for building agents and workflows based on [coze-dev/coze-studio](https://github.com/coze-dev/coze-studio).

---

### Langflow

Visual builder for AI agents and workflows based on [langflow-ai/langflow](https://github.com/langflow-ai/langflow).

---

### Dify

Production agentic workflow and RAG platform based on [langgenius/dify](https://github.com/langgenius/dify).

Upstream license is modified Apache-2.0 with additional restrictions.

---

### Sim

Collaborative workspace to build, deploy, and monitor AI agents and workflows based on [simstudioai/sim](https://github.com/simstudioai/sim).

---

### Eliza

Open-source agentic operating system for autonomous and multi-agent apps based on [elizaOS/eliza](https://github.com/elizaOS/eliza).

---

### AutoGPT

Accessible autonomous agent platform for building and running agents based on [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT).

Upstream is mixed — MIT for much of the repo; `autogpt_platform/` uses Polyform Shield (additional commercial restrictions).

---

### Letta

Platform for stateful agents with advanced memory that learn over time based on [letta-ai/letta](https://github.com/letta-ai/letta).

---

### Parlant

Open platform for building customer-facing chat agents based on [emcie-co/parlant](https://github.com/emcie-co/parlant).

---

### DeepSeek Harness

Plugin-based general-purpose agent harness with a one-command Web UI based on [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness).

This project is a developer preview; the upstream README states there will be compatibility-breaking changes.

---

### BISHENG

Enterprise agent platform with workflows, RAG and desktop agents based on [dataelement/bisheng](https://github.com/dataelement/bisheng).

---

## Workflow and Automation

### Activepieces

Open-source AI agents and MCP-centric workflow automation based on [activepieces/activepieces](https://github.com/activepieces/activepieces).

Core is MIT; packages/ee is separately licensed.

---

### n8n

Fair-code workflow automation platform with native AI capabilities based on [n8n-io/n8n](https://github.com/n8n-io/n8n).

Upstream license is Sustainable Use License (fair-code) with additional commercial restrictions.

---

### n8n Self-hosted AI Starter Kit

Official n8n starter kit for spinning up a local, self-hosted AI and automation environment based on [n8n-io/self-hosted-ai-starter-kit](https://github.com/n8n-io/self-hosted-ai-starter-kit).

---

## RAG and Knowledge

Start with [RAGFlow](#ragflow) for complex documents and citations, [AnythingLLM](#anythingllm) for a local-first workspace, or [FastGPT](#fastgpt) to build visual workflows around a knowledge base.

### RAGFlow

RAG engine for parsing complex documents and citing sources in answers based on [infiniflow/ragflow](https://github.com/infiniflow/ragflow).

---

### AnythingLLM

Local-first all-in-one LLM workspace with agents and RAG based on [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm).

---

### FastGPT

Knowledge-based RAG and visual AI workflow platform based on [labring/FastGPT](https://github.com/labring/FastGPT).

Upstream license is Apache-2.0 with additional restrictions.

---

### WrenAI

Governed text-to-SQL / GenBI agent stack based on [Canner/WrenAI](https://github.com/Canner/WrenAI).

---

### MaxKB

Open-source platform for building enterprise-grade agents with RAG and workflows based on [1Panel-dev/MaxKB](https://github.com/1Panel-dev/MaxKB).

Upstream license is GPL-3.0.

---

### SurfSense

Privacy-focused, air-gapped NotebookLM alternative and document research agent based on [MODSetter/SurfSense](https://github.com/MODSetter/SurfSense).

---

### Open Notebook

Open-source, self-hostable NotebookLM alternative based on [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook).

---

### WeKnora

Open-source LLM knowledge platform that turns documents into a queryable RAG, an autonomous reasoning agent, and a self-maintaining Wiki based on [Tencent/WeKnora](https://github.com/Tencent/WeKnora).

---

### Onyx

Open-source enterprise AI chat and knowledge retrieval platform (formerly Danswer) based on [onyx-dot-app/onyx](https://github.com/onyx-dot-app/onyx).

Upstream license is mixed: MIT for the core, with the Onyx Enterprise License for the `ee/` directories.

---

## Research and Briefing

### GPT-Researcher

Autonomous deep-research agent for any topic based on [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher).

---

### Vane

Open-source AI answer engine and Perplexity alternative, formerly Perplexica, based on [ItzCrazyKns/Vane](https://github.com/ItzCrazyKns/Vane).

---

### Horizon

Open-source AI news radar that collects sources by interest, deduplicates them, and generates daily briefings in English and Chinese, that you can run locally or with Docker based on [Thysrael/Horizon](https://github.com/Thysrael/Horizon).

---

### TrendRadar

Trend monitor that filters trending topics and RSS feeds by keyword or AI and sends scheduled alerts based on [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar).

Upstream license is GPL-3.0.

---

## Browser Agents

### Browser Use

Open-source library and harness for AI browser agents based on [browser-use/browser-use](https://github.com/browser-use/browser-use).

---

### Skyvern

Browser workflow and RPA product driven by vision models based on [Skyvern-AI/skyvern](https://github.com/Skyvern-AI/skyvern).

Upstream license is AGPL-3.0.

---

### Magentic-UI

Microsoft's experimental human-in-the-loop agent that works across the browser and local file system (now called MagenticLite) based on [microsoft/magentic-ui](https://github.com/microsoft/magentic-ui).

---

### Page Agent

In-page JavaScript GUI agent that is embedded in a web page with one script and controls the page's interface with natural language based on [alibaba/page-agent](https://github.com/alibaba/page-agent).

---

## Voice

### Pipecat

Open-source framework for realtime voice and multimodal agents based on [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat).

---

### Airi

Self-hosted digital companion with real-time voice chat and cross-platform web, macOS, and Windows clients based on [moeru-ai/airi](https://github.com/moeru-ai/airi).

---

### Handy

Desktop dictation app with a global shortcut, offline speech recognition and automatic text insertion into the active field based on [cjpais/Handy](https://github.com/cjpais/Handy).

---

### Meetily

Meeting assistant with live on-device transcription and AI summaries of meetings or imported recordings based on [Zackriya-Solutions/meetily](https://github.com/Zackriya-Solutions/meetily).

---

### Podcastfy

Python toolkit for turning web pages, PDFs and images into conversational podcasts in multiple languages based on [souzatharsis/podcastfy](https://github.com/souzatharsis/podcastfy).

Upstream license is Apache-2.0; the maintainers request attribution in software that uses Podcastfy.

---

## Video and Media

### MoneyPrinterTurbo

Automated AI workflow that generates HD short videos from a topic or keyword based on [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo).

---

### OpenMontage

Agent video production system that turns a coding assistant into a video studio via skills and knowledge files based on [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage).

Upstream license is AGPL-3.0.

---

### HyperFrames

Open-source AI video editor from HeyGen, with a free Studio desktop app, that can also render videos from Claude Code or Codex based on [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes).

---

### OpenFilm

Open-source AI video agent studio that turns a coding agent into a filmmaker, with a timeline and picture editor so people and the agent can revise the result together based on [openfilm/openfilm](https://github.com/openfilm/openfilm).

---

### AutoClip

Local-first open-source OpusClip alternative that turns long videos or livestreams into short clips, with captions, covers, and post copy based on [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip).

---

### Toonflow

Open-source AI short-drama and motion-comic studio with an infinite canvas, storyboarding, image and video generation, and a canvas AI assistant, that you can run locally or with Docker based on [HBAI-Ltd/Toonflow-app](https://github.com/HBAI-Ltd/Toonflow-app).

---

## Design and Office

### Open Design

Collaborative AI design agent workspace based on [nexu-io/open-design](https://github.com/nexu-io/open-design).

---

### GenOffice

Open-source AI Office suite for Word, Excel, PowerPoint, and PDF, with a built-in agent based on [genspark-ai/genoffice](https://github.com/genspark-ai/genoffice).

---

### next-ai-draw-io

AI diagramming app and MCP server that creates and edits draw.io flowcharts and architecture diagrams through chat on web and desktop based on [DayuanJiang/next-ai-draw-io](https://github.com/DayuanJiang/next-ai-draw-io).

---

### Data Formulator

AI data analysis workspace for asking questions about tables, comparing charts and sharing reports based on [microsoft/data-formulator](https://github.com/microsoft/data-formulator).

---

### Onlook

Local-first desktop editor that opens a Git repository on your computer, runs its dev server, and shows the live app on a canvas for visual design, with a connected Claude Code or ChatGPT/Codex agent editing the project's code based on [onlook-dev/onlook](https://github.com/onlook-dev/onlook).

---

### Presenton

AI presentation generator that turns prompts or documents into slide decks and exports editable PowerPoint files or PDFs based on [presenton/presenton](https://github.com/presenton/presenton).

---

## Team Workspaces

### Paperclip

Open-source app for managing agents at work based on [paperclipai/paperclip](https://github.com/paperclipai/paperclip).

---

### LobeHub

Chief Agent Operator for hiring, scheduling, and reporting on AI agent teams based on [lobehub/lobehub](https://github.com/lobehub/lobehub).

Upstream license is Apache-2.0 with additional commercial restrictions for derivatives.

---

### Orkas

Local-first desktop AI team where a Commander breaks goals into tasks and dispatches built-in specialists plus Claude Code, Codex, OpenCode, OpenClaw and Hermes based on [Orkas-AI/Orkas](https://github.com/Orkas-AI/Orkas).

---

### qm

YC Labs' multiplayer agent harness for teams based on [yc-software/qm](https://github.com/yc-software/qm).

---

### Multica

Open-source, self-hostable team workspace where humans and AI agents work together based on [multica-ai/multica](https://github.com/multica-ai/multica).

Upstream license is Apache-2.0 with additional commercial and branding restrictions; `ee/` is separately licensed.

---

### Buzz

Self-hostable workspace from Block where humans and AI agents share rooms on a Nostr relay, with signed events, patches, CI, canvases, and voice huddles based on [block/buzz](https://github.com/block/buzz).

---

## Model Gateways

### magpie

Menu-bar local gateway that unifies model and account selection for Claude Code, Codex, Gemini CLI, OpenCode, and similar agents, and fails over when a quota runs out based on [yetone/magpie](https://github.com/yetone/magpie).

---

### OmniRoute

Self-hostable multi-provider AI gateway for coding agents with quota-aware auto-fallback, token compression, and desktop or PWA management based on [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute).

---

## Finance and Trading

### Vibe-Trading

Personal trading agent based on [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading).

---

### TradingAgents

Multi-agent financial trading application based on [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents).

---

### ai-hedge-fund

Multi-agent AI hedge fund team for investment research and trading decisions based on [virattt/ai-hedge-fund](https://github.com/virattt/ai-hedge-fund).

---

## Education

### DeepTutor

Agent-native AI tutoring workspace based on [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor).

---

### OpenMAIC

Tsinghua's multi-agent interactive classroom, deployable in one click, based on [THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC).

---

### LearnHarness

Desktop learning agent that measures what you already understand, then plans, teaches, and practices toward a goal, carrying knowledge across sessions with a knowledge graph based on [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness).

Upstream license is AGPL-3.0.

---

## Security

### PentAGI

Fully autonomous penetration-testing agent system based on [vxcontrol/pentagi](https://github.com/vxcontrol/pentagi).

---

## Career

### career-ops

Open-source job search agent that scans listings, scores jobs against a resume, tailors ATS-friendly resumes and cover letters, and prepares interviews based on [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops).

---

## Social and Scheduling

### Postiz

Self-hosted social media management platform for scheduling, automating, and analyzing posts, with a Smart Agent plus MCP and CLI, that you can run with Docker based on [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app).

Upstream license is AGPL-3.0.

---

### AiToEarn

AI content marketing agent that generates video and image posts, schedules and publishes them to Chinese and international social platforms, and can be used through MCP or self-hosted with Docker Compose based on [yikart/AiToEarn](https://github.com/yikart/AiToEarn).

---

## General Agents

### DeerFlow

Multi-agent framework for research, coding and content creation based on [bytedance/deer-flow](https://github.com/bytedance/deer-flow).

---

### OpenManus

General-purpose Manus-style agent that can be started locally based on [FoundationAgents/OpenManus](https://github.com/FoundationAgents/OpenManus).

---

### AgenticSeek

Fully local Manus alternative that thinks, browses the web and writes code without cloud APIs based on [Fosowl/agenticSeek](https://github.com/Fosowl/agenticSeek).

Upstream license is GPL-3.0.

---

## Getting Started

### Vectoree Starter

Local chat app with user accounts, image uploads and conversation history based on [VectoreeAI/vectoree-starter](https://github.com/VectoreeAI/vectoree-starter).

---

## Related lists

Other curated lists in the same neighborhood — agents, skills, and templates people already use. Complementary reading, not a ranking.

- [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) — classic awesome list of AI agents and agent frameworks
- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) — Claude Code resources, commands, and workflows
- [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) — installable agent skills
- [mergisi/awesome-openclaw-agents](https://github.com/mergisi/awesome-openclaw-agents) — OpenClaw-oriented agent templates
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) — Model Context Protocol servers
- [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) — Claude Code subagents
- [kaushikb11/awesome-llm-agents](https://github.com/kaushikb11/awesome-llm-agents) — LLM agents and multi-agent frameworks

## Contributing

Have an AI agent template worth sharing? Open a pull request.

Read [contributing.md](contributing.md) first. It is the maintenance guide for this list: what gets listed, how a card is written, which category it belongs in, and the limit of three new entries in one pull request. The same file includes the Chinese guide.

## About Vectoree

[Vectoree](https://vectoree.ai/) provides infrastructure for building and running AI agents, including model access, authentication, database, storage, and other backend capabilities.

Official starter docs are at [docs.vectoree.ai/templates](https://docs.vectoree.ai/templates). Templates in the dashboard are at [vectoree.ai/dashboard/templates](https://vectoree.ai/dashboard/templates).

Blog: [blog.vectoree.ai](https://blog.vectoree.ai) · [VectoreeAI/blog](https://github.com/VectoreeAI/blog)

## Disclaimer

A listing is not a quality ranking, not a security review, and not permanent. These templates are third-party projects. Read the upstream repository before you deploy one.

Listed projects may show a badge that points back at this list:

[![Listed on Awesome AI Agent Templates](https://img.shields.io/badge/listed%20on-awesome%20ai%20agent%20templates-blue)](https://github.com/VectoreeAI/awesome-ai-agents-templates)

> Generated from [`data/templates/`](data/templates/). Do not hand-edit this file. Edit a data file and run `python3 scripts/generate_readmes.py`.
