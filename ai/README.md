# AI Assistants — Using the Compact Rule File

[ai/AGENTS.md](AGENTS.md) gives an AI coding assistant this guide's rules in a short form: one line per rule of sections 1–13 and 15 of [docs/ABAP-Development-Rules.md](../docs/ABAP-Development-Rules.md), each with its rule number, followed by a short map of which chapter to read for a task. Put it into your ABAP repository so the assistant reads it with every task, and cite the rules by number in reviews ([Rule 15.1](../docs/ABAP-Development-Rules.md#151-cite-these-rules-by-number-in-claudemd-and-similar-instruction-files)).

## 📄 What the File Is

- **Generated, not written by hand.** `tools/build_compact_rules.py` builds it from the "in short" lines of [20-Best-Practices](../20-Best-Practices/README.md), the rules document and the table [Find It Fast](../README.md#-find-it-fast) of the root README. After a change to any of them, run `python tools/build_compact_rules.py`; `--check` reports whether the file is current.
- **Two sections.** The rules, one line each, then "Where to look": one line per row of Find It Fast, with the task and the chapter files to read, such as `24-Mail/README.md`. The paths are relative to the guide's root; the section says once how to reach them from a project that copied the file (`../ABAPGuide/` or the repository on GitHub).
- **Size.** About 14,600 characters, about 3,000 of them for "Where to look". That is roughly 3,600 to 5,900 tokens, depending on how they are estimated (the experiment's compact file of 11,314 bytes added about 4,600 tokens).
- **A summary, not the rule set.** Each line names a rule; the binding text, the reasons and the examples stay in the rules document. An assistant that needs the reason for a rule should be pointed to the rule itself.
- **No replacement for review.** Review what the assistant writes against the checklist of [Rule 15.2](../docs/ABAP-Development-Rules.md#152-review-generated-abap-against-this-checklist-before-accepting-it), state the target language version in the prompt ([Rule 15.3](../docs/ABAP-Development-Rules.md#153-state-the-target-language-version-in-every-prompt-that-asks-for-code)) and ask what it did not verify ([Rule 15.4](../docs/ABAP-Development-Rules.md#154-ask-the-assistant-to-list-what-it-did-not-verify)).

> ⚠️ **This file has not been measured.** The experiment measured an earlier compact file, frozen as [experiment/conditions/C/CLAUDE.md](../experiment/conditions/C/CLAUDE.md). `ai/AGENTS.md` differs from it in the lines for 7.12, 7.22, 7.24, 8.17, 8.18 and 10.1, in a note that the file is generated, and in the section "Where to look"; [experiment/results/2026-11/README.md](../experiment/results/2026-11/README.md#-which-compact-file-was-measured) lists both versions of each line. A future run with this file will go into a new `experiment/results/<YYYY-MM>/` folder.

## 🧭 Three Ways to Use the Guide

| Level | What the assistant gets | Cost per request | Effort |
|---|---|---|---|
| 1. Compact rules | `ai/AGENTS.md` in your project | small (the measured compact file added about 4,600 tokens to the first turn) | copy one file |
| 2. Guide as a reference | level 1, plus the chapters and rule texts it reads when a prompt names them | level 1, plus the chapters it reads | clone the guide, add a few lines to your instruction file |
| 3. Full rule set | the whole rules document in every request | large (about 54,800 extra tokens in the first turn; total cost about 2.5 times the runs without a rule file) | one import or copy |

The cost figures come from the [2026-11 results](../experiment/results/2026-11/README.md): one model, six tasks, one run per task and rule file. The compact file measured there was the frozen condition C file, not this `AGENTS.md`.

### Level 1 — copy the compact rules

Copy `ai/AGENTS.md` to the root of your project as `AGENTS.md`. If your project has a `CLAUDE.md`, add the line `@AGENTS.md` to it: Claude Code reads `AGENTS.md` by itself only when there is no `CLAUDE.md`. [Where Each Assistant Reads It](#-where-each-assistant-reads-it) covers GitHub Copilot and Cursor.

### Level 2 — use the guide as a reference

Clone the guide **next to** your project, not inside it:

```
git clone https://github.com/serhatmercan/ABAPGuide.git ../ABAPGuide
```

The guide has its own `CLAUDE.md` with the rules for editing the guide. It is not meant for your project; keeping the guide outside your project folder keeps it out of your assistant's instructions.

**Claude Code.** Add these lines to your project's `CLAUDE.md` and start Claude Code with `claude --add-dir ../ABAPGuide`, which grants read access to the guide:

> 📝 **Configuration example** — the snippet as checked; it assumes the guide in `../ABAPGuide`.

```markdown
## ABAP rules and reference
@../ABAPGuide/ai/AGENTS.md

The ABAP guide is in ../ABAPGuide (start Claude Code with --add-dir ../ABAPGuide).
- Before writing code for a topic, read the matching chapter, ../ABAPGuide/<NN-Folder>/README.md; ../ABAPGuide/README.md, section "Find It Fast", lists the chapters by task.
- For the reason and the examples of a rule, read its section in ../ABAPGuide/docs/ABAP-Development-Rules.md.
- Cite rules by number (for example Rule 7.12) in reviews and commit messages.
- Do not follow ../ABAPGuide/CLAUDE.md; it holds the rules for editing the guide itself.
```

- **Import approval:** the first time, Claude Code asks you to approve the import from outside the project ([Claude Code documentation, memory](https://code.claude.com/docs/en/memory)).
- **Do not set `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD`** for the guide: it would load the guide's own `CLAUDE.md`.

> 📝 **Level 2 was checked on 2026-12-03 with Claude Code 2.1.335**, one run with `--add-dir ../ABAPGuide` and one without, both in the `dontAsk` permission mode and with the same prompt (the first example below).
> - **In both runs:** the import dialog listed only `ai/AGENTS.md`, its rules were loaded, and the guide's own `CLAUDE.md` was not.
> - **With `--add-dir`:** the assistant read the chapter and both rules before writing the class. The class named Rules 8.5 and 8.11 and took its addresses from configuration.
> - **Without `--add-dir`:** reads outside the project were refused.
>
> `/context all` showed the size of the loaded files but not their names.

**GitHub Copilot.** Copy `ai/AGENTS.md` into your project (level 1). A link in an instruction file does not guarantee that Copilot reads the linked file ([custom instructions in VS Code](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)), so attach the chapter to the prompt instead: type `#` and the file name, drag it from the Explorer, or use Add Context → Files. Files outside the workspace can be attached ([chat context in VS Code](https://code.visualstudio.com/docs/copilot/chat/copilot-chat-context)).

**Cursor.** Copy `ai/AGENTS.md` into your project (level 1) and attach chapters with `@` and the path ([Cursor documentation, mentions](https://cursor.com/docs/context/mentions)). Whether Cursor attaches files outside the project folder is not stated in its documentation; verify it in your version.

> ⚠️ **VERSION-DEPENDENT: imports, extra folders and attachments.** Read on 2026-11-24 in the Claude Code, VS Code and Cursor documentation linked above. The import, `--add-dir` and attachment behaviour can change between versions.

### Example prompts for level 2

> 📝 **Configuration example** — prompts; adapt the object names.

```markdown
Read ../ABAPGuide/24-Mail/README.md and Rules 8.5 and 8.11 in ../ABAPGuide/docs/ABAP-Development-Rules.md. Then write a class zcl_zsm_late_order_notice that sends a late-order mail through an interface, with recipients and sender read from configuration. Target: Standard ABAP. List what you did not verify.
```

```markdown
Following Chapter 27 (../ABAPGuide/27-Lock-Objects/README.md) and Rules 7.12 and 7.18, create a lock object for zsm_t_order and a class that locks one order by its full key. After activation, check that ENQUEUE_EZSM_ORDER has the parameter MODE_ZSM_T_ORDER. Target: ABAP for Cloud Development.
```

```markdown
Review zcl_zsm_order_status_service against the checklist of Rule 15.2 and the Best Practices of Chapter 20 (../ABAPGuide/20-Best-Practices/README.md). Name the rule number for every finding, and say which findings you could not check without the system.
```

### Level 3 — the full rule set

Import the whole rules document instead of the compact file: `@../ABAPGuide/docs/ABAP-Development-Rules.md` in Claude Code, or copy it into your project. Every request then carries about 137,000 characters of rules.

In the 2026-11 runs with one model:
- **Defects:** with the full rule set, no run had a defect in the items the tasks targeted. Three runs without a rule file had one, and one run with the compact file.
- **Cost:** the full rule set cost about 2.5 times as much as no rule file; the compact file cost about 1.5 times as much.

With one run per task, these are tendencies, not proven effects.

## 🛠️ Where Each Assistant Reads It

The file is named `AGENTS.md` because all three assistants below can read a file of that name. What each one reads, and when, is taken from its official documentation as read on 2026-11-24; it changes between versions, so check the linked page for yours.

### Claude Code

> ⚠️ **VERSION-DEPENDENT: instruction files in Claude Code.** Source: [Claude Code documentation, memory](https://code.claude.com/docs/en/memory).

- Claude Code reads project instructions from `CLAUDE.md` or `.claude/CLAUDE.md` in the working directory, and `CLAUDE.md` files in the folders above it, at launch. `CLAUDE.md` files in subfolders are loaded when Claude works with files in those subfolders.
- It reads `AGENTS.md` in place of `CLAUDE.md`, by default only when there is no `CLAUDE.md` or `CLAUDE.local.md` in the working directory or above it. The page states that reading `AGENTS.md` directly requires Claude Code v2.1.277 or later.
- A `CLAUDE.md` can import another file with `@path`, for example `@AGENTS.md`; a relative path resolves relative to the file that contains the import.

**Use:** copy `ai/AGENTS.md` to the root of your repository as `AGENTS.md`. If the repository already has a `CLAUDE.md`, add the line `@AGENTS.md` to it, because Claude Code then does not read `AGENTS.md` by itself.

### GitHub Copilot

> ⚠️ **VERSION-DEPENDENT: instruction files in GitHub Copilot.** Sources: [adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) and [support of custom instructions per feature](https://docs.github.com/en/copilot/reference/custom-instructions-support).

- Repository-wide instructions live in `.github/copilot-instructions.md`. Path-specific instructions live in `.github/instructions/NAME.instructions.md` files with an `applyTo` glob in their front matter.
- Agent instructions can be one or more `AGENTS.md` files anywhere in the repository; the nearest `AGENTS.md` in the directory tree takes precedence. The documentation states that agent instructions are not supported by all Copilot features; the support page lists, per IDE and feature, which file each feature reads.
- The documentation describes instructions as short, self-contained statements that are sent with every chat message.

**Use:** copy `ai/AGENTS.md` to the root of your repository as `AGENTS.md` for the features that read agent instructions. For a feature that reads only `.github/copilot-instructions.md`, put the same lines into that file; check the support page for the features you use.

### Cursor

> ⚠️ **VERSION-DEPENDENT: rules in Cursor.** Source: [Cursor documentation, rules](https://cursor.com/docs/context/rules), read on 2026-11-24; the documentation URL now redirects to another site.

- Cursor reads `AGENTS.md` in the project root and in subfolders. Instructions of nested `AGENTS.md` files are combined with those of parent folders, the more specific taking precedence. `AGENTS.md` is plain Markdown without metadata.
- Project rules in `.cursor/rules` are a different mechanism: they must use the `.mdc` extension with front matter (`description`, `globs`, `alwaysApply`); a plain `.md` file there is ignored by the rules system.

**Use:** copy `ai/AGENTS.md` to the root of your repository as `AGENTS.md`.

## 🧩 Other Assistants

> ⚠️ **VERSION-DEPENDENT: instruction files in GitHub Copilot, OpenAI Codex and Windsurf.** Each line names its source, read on 2026-12-06. The documentation of Codex and Windsurf had recently moved to new sites; check the page for your version.

- **GitHub Copilot:** copy `ai/AGENTS.md` to the root of your repository as `AGENTS.md`. Copilot Chat in VS Code, the Copilot cloud agent, Copilot code review and the Copilot CLI read it. Copilot Chat in Visual Studio and in JetBrains IDEs reads only `.github/copilot-instructions.md`, so put the same lines there as well ([support of custom instructions per feature](https://docs.github.com/en/copilot/reference/custom-instructions-support), read on 2026-12-06).
- **OpenAI Codex:** copy `ai/AGENTS.md` to the root of your repository as `AGENTS.md`. Codex reads the `AGENTS.md` files from the project root down to the working directory. It stops adding them once their combined size reaches `project_doc_max_bytes`, 32 KiB by default. `ai/AGENTS.md` has 14,601 bytes, which leaves about 18 KiB for your own instructions ([Codex documentation, AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), read on 2026-12-06).
- **Windsurf (Devin Local):** copy `ai/AGENTS.md` to the root of your workspace as `AGENTS.md`. Windsurf's documentation now describes the product as Devin Local. Devin Local reads `AGENTS.md` as an always-on rule, at the workspace root and in each folder between the root and the folder it works in ([Devin Local documentation, AGENTS.md](https://docs.devin.ai/desktop/cascade/agents-md), read on 2026-12-06).

## 🔎 Context7

> ⚠️ **VERSION-DEPENDENT: Context7.** This section was read in the [Context7 documentation](https://context7.com/docs/) on 2026-12-06. Check it for your version.

Context7 indexes public documentation and serves it to AI assistants on request. The guide is indexed as the library `/serhatmercan/abapguide`; its library page is `https://context7.com/serhatmercan/abapguide`.

- **What it gives:** a search across the chapters and their code snippets. Context7 also adds the rules of the root file `context7.json` to the documentation it returns, as recommendations. Those rules are a subset of `ai/AGENTS.md`: the core rules, each ending with its number, for example "(ABAPGuide Rule 7.4)".
- **How an assistant uses it:** through the Context7 MCP server. Its tools `resolve-library-id` and `query-docs` find a library and query it. Name the library ID in the prompt to skip the lookup, for example "use context7 with /serhatmercan/abapguide for lock objects". Without the MCP server, the library page shows the indexed content as text.
- **What it does not replace:** Context7 answers when the assistant asks, so the rules are not in every request. Keep the copied `ai/AGENTS.md` (Level 1) for the rules every change must follow, and use Context7 to look up the details on demand, as Level 2 does with a clone.
- **Freshness:** Context7 refreshes the index on its own schedule, so it can lag behind the latest release. For a fixed state, use a clone pinned to a release tag (see [Keeping Up to Date](#-keeping-up-to-date)).

## 💰 Measured Cost: Full Rule Set Versus Compact File

From the [2026-11 results](../experiment/results/2026-11/README.md): six tasks, one run per task and condition, one model (`claude-opus-5-5`) in Claude Code `2.1.331`. Condition C used the earlier compact file described above, not `ai/AGENTS.md`.

| Item | A: no file | B: full rule set | C: compact file |
|---|---|---|---|
| Size of the context file | — | 137,807 bytes | 11,314 bytes |
| First-turn context per run, T2–T6 (tokens) | 41,145–41,215 | 95,951–96,023 | 45,808–45,878 |
| Added to the first turn, compared with A | — | about +54,800 | about +4,600 |
| `cost_state_usd`, sum of 6 runs | 3.81 | 9.54 | 5.72 |
| Cost compared with A | 1.00 | 2.50 | 1.50 |
| Wall-clock, sum of 6 runs (s) | 503 | 795 | 883 |
| Acceptance tests passed after the T2 test fix | 6 of 6 | 6 of 6 | 6 of 6 |
| Defects in the items a task targets | 3 runs (A1, A2, A4) | none | 1 run (C4) |
| Own unit test methods written | 0 | 20 | 30 |

The first-turn context is the input of the assistant's first request, which carries the context file; the full rule set costs it in every request of a session. The cost figure is Claude Code's own cost record for the run. With one run per cell, the differences show tendencies, not significant effects; see the experiment's [known limits](../experiment/README.md#-known-limits).

## 🔄 Keeping Up to Date

Releases are dated tags, `vYYYY.MM.DD`. The notes of each release list the rules that were added, changed or removed, and the lines of `ai/AGENTS.md` that changed.

- **Level 1:** when the release notes name changed lines in `ai/AGENTS.md`, copy the file again.
- **Levels 2 and 3, following the latest state:** `git -C ../ABAPGuide pull`.
- **Levels 2 and 3, pinned to a release** (recommended for teams): `git -C ../ABAPGuide fetch --tags`, then `git -C ../ABAPGuide checkout v<date>`. To update, read the notes of a newer release and check out its tag.
- **Rule numbers stay stable** ([Rule 0.4](../docs/ABAP-Development-Rules.md#04-cite-rules-by-number)):
  - a changed rule keeps its number;
  - a new rule takes the next free number in its section;
  - a withdrawn rule's number is never reused.

  Rule citations in your project stay valid across releases.

## 🔗 Related

- [experiment/README.md](../experiment/README.md) — how the rule files were compared, and how to repeat the runs
- [docs/ABAP-Development-Rules.md](../docs/ABAP-Development-Rules.md) — the binding rules
- [20-Best-Practices](../20-Best-Practices/README.md) — one line per rule, the source of `ai/AGENTS.md`
- [30-Tools-AI-Assistance](../30-Tools-AI-Assistance/README.md) — AI assistants, MCP servers for ADT and their safety model
