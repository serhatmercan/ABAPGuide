# ABAPGuide — A Practical SAP ABAP Engineering Reference

**At a glance**

- **35 chapters**, with a lifecycle label on every technology.
- **158 numbered rules** in [docs/ABAP-Development-Rules.md](docs/ABAP-Development-Rules.md). 153 of them stand one line each in [ai/AGENTS.md](ai/AGENTS.md) for AI assistants; the 5 rules of section 0 say how the rule set itself works and are left out ([Use It with Your AI Assistant](#-use-it-with-your-ai-assistant)).
- **Measured:** in 6 tasks, the assistant made 3 mistakes that the tests did not catch without the rules, none with the full rule set, and one with an earlier compact file ([results](experiment/results/2026-11/README.md)).
- **Context7:** indexed as `/serhatmercan/abapguide`, benchmark score 89 (as of 2026-12-23).

A working reference for SAP ABAP as it is actually written in productive landscapes — from classic procedural and dynpro code through ABAP Objects to modern expression syntax and ABAP SQL. Built from accumulated real SAP project notes, patterns and examples, and organised so that each technology carries an explicit **lifecycle status**: what is current, what is classic but still live, and what is there for historical reference.

That last part is the point. Real SAP systems run several generations of ABAP at once. A reference that shows only the newest syntax is no help when you open a twelve-year-old pricing routine; one that shows everything without saying which is which is no help either.

### Scope

- **Covers:** ABAP language fundamentals, internal tables, ABAP SQL, modularization, ABAP Objects, classical reports, selection screens and dynpro, three generations of ALV, batch input, BAPIs, BAdIs and the enhancement framework, messages and exceptions, performance, ABAP Unit, debugging and troubleshooting, mail, HTTP, table maintenance, lock objects, Adobe forms, transport and quality gates, development tools and AI assistance, business workflow, and IDoc and ALE — including the modern (7.40-generation) expression syntax throughout.
- **Does not cover:** RAP, CDS, AMDP, or ABAP Cloud beyond the boundary explained in [Chapter 21](21-Classic-vs-Modern-ABAP/README.md). That is a deliberate boundary, not an oversight.
- **Coding rules:** new and changed examples follow [docs/ABAP-Development-Rules.md](docs/ABAP-Development-Rules.md).
- **Examples are illustrative.** They are written to teach a pattern, not to be dropped into production unchanged. See [How to Use](#-how-to-use).
- **Not official SAP documentation.** For anything version-sensitive, the [ABAP Keyword Documentation](https://help.sap.com/doc/abapdocu_latest_index_htm/latest/en-US/index.htm) is the authority.

## 🤖 Use It with Your AI Assistant

1. **Copy the rules into your project.** Put [ai/AGENTS.md](ai/AGENTS.md), one line per rule, at the root of your ABAP project. Claude Code, GitHub Copilot and Cursor can read a file of that name. Claude Code reads AGENTS.md only when the folder and the folders above it have no CLAUDE.md; with a CLAUDE.md, import the file there (`@path/to/AGENTS.md`). A project that uses both guides imports both files from its CLAUDE.md.
2. **Use the guide as a reference.** Clone this repository next to your project, point your instruction file to it, and name chapters and rules in your prompts ("follow Chapter 24 and Rules 8.5 and 8.11").
3. **Give it the full rule set** when cost matters less than detail: [docs/ABAP-Development-Rules.md](docs/ABAP-Development-Rules.md). In a [small experiment](experiment/README.md) it cost about 2.5 times as much as no rule file, the compact file about 1.5 times.
4. **With Context7:** the guide is indexed as `/serhatmercan/abapguide`. Assistants with the Context7 MCP server query it on demand; this adds to the copied rules and does not replace them ([ai/README.md](ai/README.md#-context7)).

[ai/README.md](ai/README.md) covers how each assistant reads these files, with an instruction snippet to paste, example prompts and how to keep your copy up to date.

The experiment behind the rules is described in the blog post [Do Rules Help AI Assistants Write Better ABAP? I Measured It.](https://community.sap.com/t5/technology-blog-posts-by-members/do-rules-help-ai-assistants-write-better-abap-i-measured-it/ba-p/14541886) on SAP Community.

## ✨ Highlights

- **35 structured chapters** plus a quick-reference Examples section
- **200+ annotated ABAP code snippets** written for this guide
- **Explicit classic-to-modern lifecycle guidance** on every major technology
- **Internal tables and modern expressions** — `VALUE`, `FOR`, `REDUCE`, `FILTER`, `COND`, table expressions, secondary keys
- **ABAP SQL in depth** — joins, subqueries, aggregation, `FOR ALL ENTRIES` and its pitfalls, dynamic SQL
- **Three ALV generations side by side** — `CL_SALV_TABLE`, `REUSE_ALV_*`, `CL_GUI_ALV_GRID`
- **Integration and extensibility** — BAPIs, BAdIs, enhancements, BDC, RFC, with the transaction and authorization implications spelled out
- **Testing and troubleshooting** — ABAP Unit with test doubles, debugging and short dumps, transport and quality gates
- **Integration components** — mail, HTTP and REST, Adobe forms, business workflow, IDoc and ALE, each behind an interface and tested without side effects

## 🧭 Classic vs Modern ABAP

**→ [Chapter 21 — Classic vs Modern ABAP](21-Classic-vs-Modern-ABAP/README.md)**

The chapter that ties the rest together: why productive landscapes contain several ABAP generations, what to use for new on-premise development, what remains classic but relevant, what is historical reference, and what changes under ABAP Cloud. Includes a decision table for the common maintenance and greenfield scenarios.

## 🔍 Find It Fast

| I need to… | Chapters |
|---|---|
| Get the language fundamentals right | [01](01-ABAP-Basics/README.md) · [02](02-Data-Types/README.md) · [03](03-Variables/README.md) · [04](04-Operators/README.md) · [05](05-Control-Statements/README.md) |
| Work with internal tables and modern expressions | [06](06-Loops/README.md) · [07](07-Internal-Tables/README.md) |
| Read or write database data safely | [08](08-Open-SQL/README.md) · [15](15-BAPIs/README.md) |
| Structure and reuse code | [09](09-Modularization/README.md) · [10](10-Objects/README.md) |
| Build a report or a screen | [11](11-Classical-Reports/README.md) · [12](12-Selection-Screens/README.md) · [13](13-ALV/README.md) |
| Run a report in the background or exchange files | [11](11-Classical-Reports/README.md) |
| Load data into a transaction that has no API | [14](14-Function-Modules/README.md) · [15](15-BAPIs/README.md) |
| Integrate or extend standard SAP | [14](14-Function-Modules/README.md) · [15](15-BAPIs/README.md) · [16](16-BADIs/README.md) · [17](17-Enhancements/README.md) |
| Report messages, raise exceptions and keep logs | [18](18-Debugging/README.md) · [15](15-BAPIs/README.md) |
| Tune runtime and memory | [19](19-Performance/README.md) |
| Review code against a checklist | [20](20-Best-Practices/README.md) |
| Write unit tests and test doubles | [22](22-ABAP-Unit/README.md) |
| Debug a problem or read a short dump | [23](23-Debugging-Troubleshooting/README.md) · [18](18-Debugging/README.md) |
| Send a mail with attachments | [24](24-Mail/README.md) · [11](11-Classical-Reports/README.md) |
| Call or provide an HTTP/REST service | [25](25-HTTP-REST/README.md) · [09](09-Modularization/README.md) |
| Let users maintain settings and Customizing | [26](26-Maintenance-Views/README.md) · [08](08-Open-SQL/README.md) |
| Protect data from concurrent changes | [27](27-Lock-Objects/README.md) · [08](08-Open-SQL/README.md) |
| Print a form or get a PDF | [28](28-Adobe-Forms/README.md) · [24](24-Mail/README.md) |
| Transport a change and pass the quality gates | [29](29-Transport-Quality-Gates/README.md) · [22](22-ABAP-Unit/README.md) |
| Set up the tools or an AI assistant | [30](30-Tools-AI-Assistance/README.md) · [20](20-Best-Practices/README.md) |
| Give an AI assistant the rules, and see what they changed | [ai/README.md](ai/README.md) · [experiment/README.md](experiment/README.md) |
| Start an approval process or react to a business event | [31](31-Business-Workflow/README.md) · [10](10-Objects/README.md) |
| Exchange documents with other systems (IDoc, ALE) | [32](32-IDoc-ALE/README.md) · [15](15-BAPIs/README.md) |
| Define tables, data elements and domains (ABAP Dictionary) | [33](33-ABAP-Dictionary/README.md) · [26](26-Maintenance-Views/README.md) · [02](02-Data-Types/README.md) |
| Check authorizations and find out why a check failed | [34](34-Authorization-Checks/README.md) · [26](26-Maintenance-Views/README.md) · [22](22-ABAP-Unit/README.md) |
| Assign document numbers and log changes | [35](35-Number-Ranges-Change-Documents/README.md) · [08](08-Open-SQL/README.md) · [27](27-Lock-Objects/README.md) |
| Decide between classic and modern | [21](21-Classic-vs-Modern-ABAP/README.md) |

## 🏷️ Lifecycle Legend

Chapters and examples are labelled with one of these. Full definitions in [Chapter 21](21-Classic-vs-Modern-ABAP/README.md#-the-five-categories-used-in-this-guide).

| Label | Meaning |
|---|---|
| **CURRENT / RECOMMENDED** | Reach for this in new on-premise development |
| **CLASSIC BUT STILL RELEVANT** | Widespread and supported; you must be able to maintain it |
| **LEGACY / HISTORICAL REFERENCE** | Superseded — read it, don't write it |
| **ABAP CLOUD / MODERN CONTEXT** | Belongs to, or explains, the ABAP Cloud development model |
| **VERSION-DEPENDENT** | Availability depends on your release — verify before relying on it |

## 📂 Chapter Reference

The Context column lists every lifecycle label a chapter uses, in the short form of the [Lifecycle Legend](#-lifecycle-legend).

| Folder | Topic | Description | Context |
|---|---|---|---|
| [01-ABAP-Basics](01-ABAP-Basics/README.md) | ABAP Basics | Program structure, report events, console class in ADT, syntax fundamentals | Current + Classic + Legacy |
| [02-Data-Types](02-Data-Types/README.md) | Data Types | Elementary types, structures, type conversions | Current + Legacy |
| [03-Variables](03-Variables/README.md) | Variables | `DATA`, `CONSTANTS`, inline declarations, `FORM`/`PERFORM` | Current + Classic + Legacy + Version-dependent |
| [04-Operators](04-Operators/README.md) | Operators | Arithmetic, comparison, built-in math functions | Current |
| [05-Control-Statements](05-Control-Statements/README.md) | Control Statements | `IF`, `CASE`, `CHECK`, `COND`, `SWITCH` | Current + Classic |
| [06-Loops](06-Loops/README.md) | Loops | `LOOP`, `DO`, `WHILE`, control breaks, `GROUP BY`, `COLLECT`, ranges | Current + Classic + Version-dependent |
| [07-Internal-Tables](07-Internal-Tables/README.md) | Internal Tables | Table types, keys, `VALUE`/`FOR`/`REDUCE`/`FILTER`, field symbols | Current + Legacy |
| [08-Open-SQL](08-Open-SQL/README.md) | ABAP SQL | `SELECT`, joins, SQL functions (`CAST`, `COALESCE`, string and date functions), aggregation, CRUD, **SAP LUW & transaction ownership** | Current + Version-dependent |
| [09-Modularization](09-Modularization/README.md) | Modularization | Function modules, conversion exits, RFC, macros, `SUBMIT` | Current + Classic + Legacy |
| [10-Objects](10-Objects/README.md) | Objects / OOP | Classes, visibility, inheritance, static vs. instance, interfaces, constructors, events | Current + Legacy |
| [11-Classical-Reports](11-Classical-Reports/README.md) | Classical Reports | List events, `WRITE`, dynamic tables + authorization, background jobs and application jobs, files | Classic + Legacy + Cloud + Version-dependent |
| [12-Selection-Screens](12-Selection-Screens/README.md) | Selection Screens & Dynpro | Selection screens, PBO/PAI, screen modification, value help, table controls, popups | Classic |
| [13-ALV](13-ALV/README.md) | ALV | `CL_SALV_TABLE`, `REUSE_ALV_*`, `CL_GUI_ALV_GRID`, field catalogs, events | Current + Classic + Legacy |
| [14-Function-Modules](14-Function-Modules/README.md) | Batch Input (BDC) & Calling Transactions | `CALL TRANSACTION … USING`, BDC tables, modes, sessions, messages, SAP LUW, authorization | Classic |
| [15-BAPIs](15-BAPIs/README.md) | BAPIs | `BAPIRET2`, transaction control, standard call pattern | Classic |
| [16-BADIs](16-BADIs/README.md) | BAdIs | Classic vs. new BAdIs, filters, implementation pattern | Current + Classic |
| [17-Enhancements](17-Enhancements/README.md) | Enhancements | User exits vs. customer exits, enhancement points, modifications | Current + Classic + Legacy + Version-dependent |
| [18-Debugging](18-Debugging/README.md) | Messages, Exceptions & Logging | `MESSAGE` and message types, translatable texts, return tables, class-based and classic exceptions, application log | Current + Classic + Version-dependent |
| [19-Performance](19-Performance/README.md) | Performance & Memory | Measuring with `SAT`, `ST05` and ADT profiling, internal table tuning, ABAP Memory, database access | Current + Classic + Version-dependent |
| [20-Best-Practices](20-Best-Practices/README.md) | Best Practices & Clean ABAP | Clean ABAP naming, classic prefixes as a reading aid, rule summaries, refactoring example, review checklist | Current + Classic + Legacy + Version-dependent |
| [21-Classic-vs-Modern-ABAP](21-Classic-vs-Modern-ABAP/README.md) | **Classic vs Modern** | **Lifecycle map, ABAP Cloud boundary, clean core and extensibility options, decision table** | **Current + Classic + Legacy + Cloud + Version-dependent — start here for context** |
| [22-ABAP-Unit](22-ABAP-Unit/README.md) | ABAP Unit | Test classes, fixtures, assertions, test doubles, ABAP SQL test environment, test seams, running tests | Current + Classic + Legacy + Version-dependent |
| [23-Debugging-Troubleshooting](23-Debugging-Troubleshooting/README.md) | Debugging & Troubleshooting | ABAP Debugger, breakpoints and watchpoints, `BREAK-POINT`/`ASSERT`/`LOG-POINT` and checkpoint groups, short dumps, troubleshooting method, common runtime errors | Current + Version-dependent |
| [24-Mail](24-Mail/README.md) | Mail (BCS) | Sending mail through an interface, BCS and the released mail API, HTML bodies, attachments, commit and monitoring, addresses from configuration, testing without sending | Current + Classic + Legacy + Cloud + Version-dependent |
| [25-HTTP-REST](25-HTTP-REST/README.md) | HTTP and REST | Calling and providing HTTP services through an interface, classic and released client and handler APIs, destinations instead of URLs, CSRF tokens, JSON, security in handlers, testing without network calls | Current + Classic + Cloud + Version-dependent |
| [26-Maintenance-Views](26-Maintenance-Views/README.md) | Table Maintenance and Maintenance Views | Customizing tables, delivery class and client, `SE54` and `SM30`, maintenance views and view clusters, authorization groups, maintenance dialog events, regeneration, Customizing transport, change logging, business configuration maintenance in ABAP Cloud | Classic + Cloud + Version-dependent |
| [27-Lock-Objects](27-Lock-Objects/README.md) | Lock Objects and the SAP Lock Concept | Lock objects, generated `ENQUEUE_`/`DEQUEUE_` modules, lock modes, `_scope` and the SAP LUW, the released lock API, a lock behind an interface, pessimistic and optimistic locking, `SM12`, locks in maintenance dialogs, testing with a lock double | Current + Classic + Cloud + Version-dependent |
| [28-Adobe-Forms](28-Adobe-Forms/README.md) | Adobe Forms and PDF Output | Form interface, form and context in `SFP`, the layout described, Adobe Document Services, `FP_JOB_OPEN` and the generated function module, the PDF as `xstring` for mail or file, the released forms API, output behind an interface, Smart Forms and SAPscript as lifecycle reference | Classic + Cloud + Version-dependent |
| [29-Transport-Quality-Gates](29-Transport-Quality-Gates/README.md) | Transport and Quality Gates | Packages and `$TMP`, clean-core development in Standard ABAP, the Change and Transport System, object locks in requests, request hygiene and a tested release rule, transport in the SAP BTP ABAP environment, ATC check variants and exemptions, adapting custom code with usage data and readiness checks, abaplint and CI | Current + Cloud |
| [30-Tools-AI-Assistance](30-Tools-AI-Assistance/README.md) | Development Tools and AI Assistance | ADT for Eclipse and VS Code, SAP GUI tools, source search, ABAP Cleaner, abapGit, what an AI assistant needs, SAP's Joule for developers, MCP servers for ADT, the safety model and observed tool limits | Current + Version-dependent |
| [31-Business-Workflow](31-Business-Workflow/README.md) | Business Workflow and My Inbox | Workflow building blocks, BOR and `IF_WORKFLOW` classes, events and type linkages, agent rules, work items in the Business Workplace and My Inbox, administration, flexible workflow, the cloud hand-over, testing without starting a workflow | Classic + Cloud |
| [32-IDoc-ALE](32-IDoc-ALE/README.md) | IDoc and ALE | IDoc structure, message types, ports, partner profiles and the distribution model, outbound processing and change pointers, inbound function modules and status handling, posting through BAPIs, monitoring and reprocessing, the cloud hand-over, testing without an IDoc | Classic + Cloud |
| [33-ABAP-Dictionary](33-ABAP-Dictionary/README.md) | ABAP Dictionary | Domains, data elements, structures and includes, table types, database tables in ADT with technical settings and indexes, foreign keys, check and text tables, search helps, reading a table definition, changing an active table, enhancement categories and appends, classic Dictionary views, the Dictionary in ABAP for Cloud Development | Current + Classic + Legacy + Cloud + Version-dependent |
| [34-Authorization-Checks](34-Authorization-Checks/README.md) | Authorization Checks | The authorization concept, `AUTHORITY-CHECK` and its return codes, `DUMMY` and `FOR USER`, where the check belongs, the check behind an interface, testing with the ABAP Unit authorization test environment, tracing a failed check, `SU24` as context, authorization in ABAP for Cloud Development | Current + Cloud + Version-dependent |
| [35-Number-Ranges-Change-Documents](35-Number-Ranges-Change-Documents/README.md) | Number Ranges and Change Documents | Number range objects, intervals and buffering, drawing a number with `CL_NUMBERRANGE_RUNTIME` and the SAP LUW, change document objects and the generated write class, reading change documents with `CL_CHDO_READ_TOOLS`, ABAP for Cloud Development and the RAP hand-over, testing with doubles | Current + Classic + Cloud + Version-dependent |
| [Examples](Examples/README.md) | Examples | Strings and regular expressions, dates/times and `utclong`, conversions | Current + Legacy + Version-dependent |

## 🚀 How to Use

1. Jump to the chapter matching your need via [Find It Fast](#-find-it-fast), or read [Chapter 21](21-Classic-vs-Modern-ABAP/README.md) first for the lifecycle map.
2. Each chapter follows the same shape: introduction → examples → best practices → common mistakes → interview & review checkpoints → related transaction codes (where relevant) → related chapters.
3. **Understand what kind of snippet you are reading:**
   - **Complete examples** — self-contained programs or classes (for instance the ALV reports in [Chapter 13](13-ALV/README.md)). These show a full working structure.
   - **Contextual snippets** — the majority. They demonstrate one statement or pattern and assume surrounding declarations. Adapt the names and types to your own program.
4. **Examples are illustrative, not production-ready as-is.** They are simplified to make the pattern visible: error handling, authorization checks and locking are shown where they are the point being made, and abbreviated where they are not. Review any snippet against your own standards before using it, and syntax-check it in your target system.
5. **Working with an AI assistant?** See [Use It with Your AI Assistant](#-use-it-with-your-ai-assistant).

## ⚙️ Compatibility & Version Notes

- This guide uses the **modern expression syntax introduced across the ABAP 7.40 generation** — inline declarations, `VALUE`, `NEW`, `CONV`, `CORRESPONDING`, `COND`, `SWITCH`, `REDUCE`, `FILTER`, `FOR`, table expressions and string templates.
- **Individual ABAP SQL features require later releases.** SQL expressions in the field list, host expressions, and internal tables as data sources all arrived progressively across the 7.4x/7.5x releases, not all at once. These are flagged **VERSION-DEPENDENT** where they appear.
- **This guide deliberately states no exact minimum release or support-package numbers.** Verify each feature against the [ABAP Keyword Documentation](https://help.sap.com/doc/abapdocu_latest_index_htm/latest/en-US/index.htm) for your target system before relying on it.
- **Terminology:** SAP's current umbrella term for the SQL statements is **ABAP SQL**; "Open SQL" is the historical name and is still in wide use. Both appear here. The chapter folder keeps its `08-Open-SQL` name so existing links continue to work.
- **Tooling:** ABAP Development Tools (ADT) are assumed; [Chapter 30](30-Tools-AI-Assistance/README.md) covers ADT for Eclipse and ADT for VS Code. The classic workbench (SE38/SE80/SE24/SE37) is assumed knowledge where transaction codes are referenced.

## 👥 Who This Is For

- **SAP developers maintaining productive ABAP** who need a working example fast, with the context to know whether the pattern is still the right one.
- **Engineers modernizing classic ABAP** who need to tell deliberate legacy from accidental legacy before they change anything.
- **Developers working across SAP GUI and modern ABAP syntax**, where both generations sit in the same program.
- **Technical leads reviewing implementation patterns** — the per-chapter review checkpoints and the [Chapter 20 checklist](20-Best-Practices/README.md) are written for that use.

Newcomers to ABAP will find the chapters readable in order, but the reference is written for people who already program.

## 🤝 Contributing

Corrections and additions are welcome — particularly anything that fixes a technical inaccuracy or clarifies a lifecycle classification.

1. Fork the repository and create a branch (`git checkout -b improvement/topic-name`).
2. Keep the existing chapter structure and lifecycle labelling.
3. For anything version-sensitive, cite the ABAP Keyword Documentation rather than asserting a release number.
4. Open a pull request describing the change.

## 💬 Feedback

Open an issue with one of the templates:

- **Content error** — a statement, code example or link that is wrong or out of date.
- **Missing topic** — something within the scope above that the guide does not cover.
- **Rule discussion** — a question about, or a proposed change to, a rule in [docs/ABAP-Development-Rules.md](docs/ABAP-Development-Rules.md).
- **Experiment result** — a run of the [experiment](experiment/README.md) on your own sandbox.

Never post system IDs, client numbers, user names, host names, customer data or screenshots that show any of them.

## 🛠️ Maintenance

- [docs/ABAP-Development-Rules.md](docs/ABAP-Development-Rules.md) is the binding rule set; [Chapter 20](20-Best-Practices/README.md) gives one line per rule and links to it.
- [ai/AGENTS.md](ai/AGENTS.md) is generated by `tools/build_compact_rules.py` from three sources: Chapter 20, the rules and the table [Find It Fast](#-find-it-fast). After a change to any of them, it is regenerated, and `python tools/build_compact_rules.py --check` must pass.
- `context7.json` configures how Context7 indexes the guide. Its rules are a hand-picked subset of [ai/AGENTS.md](ai/AGENTS.md), each ending with its rule number; when one of those rules changes, its line in `context7.json` changes with it.
- Experiment results are dated and frozen. A new run goes into a new `experiment/results/<YYYY-MM>/` folder; corrections to published material go into the errata list of [experiment/README.md](experiment/README.md).
- Statements that depend on a release or a tool version are labelled `VERSION-DEPENDENT` and point to the official documentation; a check is claimed only after it ran ([Rule 13.5](docs/ABAP-Development-Rules.md#135-claim-a-check-in-the-guides-only-after-it-ran-and-record-it)).

## 🔗 Related Guides

| Guide | Focus |
|---|---|
| **ABAPGuide** (this repository) | ABAP language and techniques, classic to modern |
| [CDSGuide](https://github.com/serhatmercan/CDSGuide) | ABAP CDS, structured route through both generations |
| [CDS-Cookbook](https://github.com/serhatmercan/CDS-Cookbook) | CDS and AMDP pattern library |
| [GWGuide](https://github.com/serhatmercan/GWGuide) | SAP Gateway: SEGW and OData V2 |
| [UIGuide](https://github.com/serhatmercan/UIGuide) | SAPUI5 and Fiori control and pattern reference |
| [JSGuide](https://github.com/serhatmercan/JSGuide) | JavaScript up to senior level: language, browser, Node.js, security, performance, testing |
| [PYGuide](https://github.com/serhatmercan/PYGuide) | Python reference with verified outputs |

## 👤 Author

**Serhat Mercan** — SAP BTP & AI Technical Lead | Generative AI for SAP | ABAP & SAP Fiori/UI5

- LinkedIn: [serhat-mercan](https://www.linkedin.com/in/serhat-mercan/)
- E-mail: serhatmercan94@gmail.com
- GitHub: [serhatmercan](https://github.com/serhatmercan)

## 📄 License

Licensed under the [MIT License](LICENSE) — free to use for learning, teaching and reference.

**Trademarks:** SAP, ABAP and other SAP products and services mentioned here are trademarks or registered trademarks of SAP SE or its affiliates in Germany and other countries. This is an independent project, not affiliated with or endorsed by SAP.
