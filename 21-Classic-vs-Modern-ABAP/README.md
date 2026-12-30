# 21 — Classic vs Modern ABAP

> **Lifecycle:** `CURRENT / RECOMMENDED`. This chapter is the lifecycle map of the guide: every lifecycle label in the other chapters points here, and every classification below is checked against the [ABAP Keyword Documentation](https://help.sap.com/doc/abapdocu_latest_index_htm/latest/en-US/index.htm) and the [ABAP Development Rules](../docs/ABAP-Development-Rules.md).

## 📖 Introduction

A productive SAP landscape is not written in one dialect. Open almost any system that has been live for more than a few years and you will find, side by side and all of it running:

- procedural ABAP — `FORM`/`PERFORM`, macros, header-line tables;
- function modules and BAPIs, some RFC-enabled, most not;
- dynpro screens, classical `WRITE` lists, and two or three generations of ALV;
- classic extensibility — user exits, customer exits, BAdIs, enhancement points;
- ABAP Objects;
- modern expression syntax and modern ABAP SQL;
- and, increasingly, code written under the constraints of the ABAP Cloud development model.

None of this is an accident, and very little of it is a mistake. Each layer was the right answer when it was written, and most of it still does its job. The engineering skill that matters is **not** knowing the newest syntax — it is knowing, for any given piece of code, whether you should leave it alone, extend it in place, or replace it.

That is what this chapter is for. It is a **map**, not a migration mandate. Existing code is aligned when it is changed anyway, not rewritten just to comply ([Rule 0.2](../docs/ABAP-Development-Rules.md#02-apply-the-rules-to-new-and-modified-code-in-every-abap-side-guide)).

> 📝 **S/4HANA is not a language version.** An on-premise S/4HANA system runs Standard ABAP. The restricted dialect is a property of each development object, its ABAP language version — see [What Changes Under ABAP Cloud](#-what-changes-under-abap-cloud).

> ⚠️ **Read this before you "modernise" anything.** Rewriting working, tested, business-critical code to use newer syntax is a cost with no business benefit and a real regression risk. Modernise when you are touching the code anyway, when the old construct is genuinely blocking you, or when the target platform requires it.

## 🗂️ The Five Categories Used in This Guide

Throughout this repository, technologies are labelled with one of these:

| Label | Meaning |
|---|---|
| **CURRENT / RECOMMENDED** | What to reach for in new on-premise ABAP development. |
| **CLASSIC BUT STILL RELEVANT** | Not the first choice for new code, but present throughout productive systems, still supported, and sometimes still the only option. You must be able to read and maintain it. |
| **LEGACY / HISTORICAL REFERENCE** | Superseded. Read it, understand it, maintain it where it exists — but do not write new code with it. |
| **ABAP CLOUD / MODERN CONTEXT** | Belongs to the ABAP Cloud development model, or describes how that model changes the picture. |
| **VERSION-DEPENDENT** | Availability depends on the release or the ABAP language version. Verify against your target system. |

> ⚠️ **"Deprecated" is deliberately absent from that list.** It is a specific claim, and this guide only uses SAP's own terminology where SAP's documentation supports it. Where the ABAP Keyword Documentation calls something *obsolete*, that word is used. The one place "deprecated" appears is as the **release state of an API**, the sense in which SAP's list of released objects uses it ([Rule 1.2](../docs/ABAP-Development-Rules.md#12-when-targeting-abap-for-cloud-development-use-only-released-apis)).

## 🟢 Current / Recommended On-Premise ABAP

What a new on-premise development should look like today.

| Area | Recommendation | Rules | Chapter |
|---|---|---|---|
| **Program structure** | ABAP Objects — classes and methods, small and single-purpose. Even a classical report benefits from a local class holding the logic. | 5.1, 5.7 | [10](../10-Objects/README.md), [01](../01-ABAP-Basics/README.md) |
| **Naming** | Descriptive names without type or scope prefixes; object names by the naming table. | 2.1–2.6 | [20](../20-Best-Practices/README.md) |
| **Expressions** | `VALUE`, `NEW`, `CONV`, `CORRESPONDING`, `COND`, `SWITCH`, `REDUCE`, `FILTER`, `FOR`, table expressions, string templates, inline declarations. | 3.1–3.19 | [03](../03-Variables/README.md), [05](../05-Control-Statements/README.md), [07](../07-Internal-Tables/README.md) |
| **Constants and Booleans** | Named constants, enumeration types for closed value sets *(VERSION-DEPENDENT)*, `abap_bool` and `xsdbool`. | 4.1–4.8 | [20](../20-Best-Practices/README.md) |
| **Dictionary objects** | Every field typed with a data element that carries field labels; tables defined in ADT source with a deliberate delivery class and enhancement category; changes to tables with data planned as migrations. CDS simple and enumerated types are the newer option for types (CDSGuide). | 7.16, 7.22, 7.23, 7.24 | [33](../33-ABAP-Dictionary/README.md) |
| **Document numbers and change logs** | Numbers from a number range object with `CL_NUMBERRANGE_RUNTIME`, drawn just before the save; change documents through the generated write object of a change document object, read with `CL_CHDO_READ_TOOLS`; both behind interfaces for testing. | 7.25, 7.26 | [35](../35-Number-Ranges-Change-Documents/README.md) |
| **Database access** | Modern ABAP SQL: comma-separated field lists, `@` host escaping, SQL expressions, joins and subqueries, aggregation in the database. | 7.1–7.8, 7.13 | [08](../08-Open-SQL/README.md) |
| **Internal tables** | Typed table categories, `SORTED`/`HASHED` where appropriate, secondary keys for frequent reads that do not use the primary key. | 9.3, 9.4 | [07](../07-Internal-Tables/README.md), [19](../19-Performance/README.md) |
| **Writing data** | The supported API for the object — a BAPI or a released interface. Never direct DML against SAP standard application tables. | 7.9, 7.15 | [15](../15-BAPIs/README.md) |
| **Transactions** | Explicit ownership: the top-level caller commits; reusable units do not. | 7.10–7.12, 7.14 | [08](../08-Open-SQL/README.md#-sap-luw--transaction-ownership) |
| **Authorization** | Explicit checks at entry points, including RFC; `WITH AUTHORITY-CHECK` on `CALL TRANSACTION`; authorization checks on generic table access. The check behind an interface, tested with the released ABAP Unit authorization test environment `CL_AUNIT_AUTHORITY_CHECK`. | 8.1, 8.9, 8.10, 8.17, 8.18 | [34](../34-Authorization-Checks/README.md), [11](../11-Classical-Reports/README.md), [14](../14-Function-Modules/README.md) |
| **Error handling** | Class-based exceptions, caught specifically, ordered most-specific first. Logs in the application log through `CL_BALI_LOG`, which SAP's release information lists as released and names as the successor of the classic `BAL_LOG_CREATE` *(VERSION-DEPENDENT in Standard ABAP)*. | 6.1–6.12 | [18](../18-Debugging/README.md#application-log-bal) |
| **Extensibility** | BAdIs — preferably released ones — over enhancement points, over exits, over modifications. | 1.3 | [16](../16-BADIs/README.md), [17](../17-Enhancements/README.md) |
| **Reporting UI** | `cl_salv_table` for display-oriented reports; `cl_gui_alv_grid` where you genuinely need editable cells and rich events. | — | [13](../13-ALV/README.md) |
| **Design for testability** | Small methods, dependencies passed in rather than reached for, `cl_abap_context_info` instead of `sy-` fields where it matters. | 5.4, 5.12 | [20](../20-Best-Practices/README.md) |
| **ABAP Unit** | Local test classes for every new class, test doubles through interfaces, the ABAP SQL and CDS test environments for database access. | 10.1–10.10 | [22](../22-ABAP-Unit/README.md) |
| **Calling and providing HTTP services** | Keep HTTP behind an interface; targets and credentials in a destination or communication arrangement; the released `IF_WEB_HTTP_CLIENT` and `IF_HTTP_SERVICE_EXTENSION` *(VERSION-DEPENDENT in Standard ABAP)*; JSON with a serializer. | 8.4, 8.5, 8.13 | [25](../25-HTTP-REST/README.md) |
| **Locking** | Lock objects behind an interface; the released `IF_ABAP_LOCK_OBJECT` *(VERSION-DEPENDENT in Standard ABAP)*; the complete key; a version check where no lock is held. | 7.12, 7.18, 7.19 | [27](../27-Lock-Objects/README.md) |
| **Settings and Customizing** | Values that change without a release in a Customizing table (delivery class C), read through a settings interface and tested with the ABAP SQL test environment. | 7.16, 8.5, 10.8 | [26](../26-Maintenance-Views/README.md) |
| **Sending mail** | Compose the mail in your own class and send it through an interface; the released mail API `CL_BCS_MAIL_MESSAGE` behind it *(VERSION-DEPENDENT in Standard ABAP)*; addresses from configuration. | 7.10, 8.11, 8.12 | [24](../24-Mail/README.md) |
| **Background processing** | An application job: a class with the released interfaces `IF_APJ_DT_EXEC_OBJECT` and `IF_APJ_RT_EXEC_OBJECT`, a catalog entry and a template, scheduled in the Fiori app or through `CL_APJ_RT_API` *(VERSION-DEPENDENT in Standard ABAP)*; the logic in testable methods. | — | [11](../11-Classical-Reports/README.md#application-jobs) |
| **Form output and PDFs** | Prepare the data in a class and render the document behind an interface that returns the PDF; the released forms API `CL_FP_ADS_UTIL` *(VERSION-DEPENDENT in Standard ABAP)*; form names and devices from configuration. | 5.13, 8.15 | [28](../28-Adobe-Forms/README.md) |
| **Documentation in code** | ABAP Doc for public APIs; pragmas, each with a reason, instead of pseudo comments. | 11.4, 11.5 | [20](../20-Best-Practices/README.md) |
| **Transport and quality gates** | One logical change per transport request, released only after the syntax check, ABAP Unit and ATC with the team check variant have passed; every finding fixed or exempted with a reason; abaplint and continuous integration where the code is serialized with abapGit. In the SAP BTP ABAP environment, changes travel as software components through Git. | 13.1–13.7 | [29](../29-Transport-Quality-Gates/README.md) |
| **Development environment** | ADT for Eclipse or ADT for VS Code in every language version; SAP GUI tools only where Standard ABAP still needs them. An AI assistant works only in a sandbox, with restricted write access, and its results are read back. | 15.6, 15.7 | [30](../30-Tools-AI-Assistance/README.md) |

> 📝 **On testing.** [22-ABAP-Unit](../22-ABAP-Unit/README.md) teaches ABAP Unit; [section 10 of the rules](../docs/ABAP-Development-Rules.md#10-testing) summarises the rules.

## 🟡 Classic but Still Relevant

These are not going away, they are not mistakes, and a technical lead who cannot read them cannot review most of the code in their own landscape.

| Technology | Why it still matters | Rules | Chapter |
|---|---|---|---|
| **Function modules** | Enormous installed base. Still the unit of RFC-callable logic, and the form every BAPI takes. | 5.1 | [09](../09-Modularization/README.md), [14](../14-Function-Modules/README.md) |
| **RFC** | The backbone of system-to-system integration on-premise. Carries real authorization and trust implications you must understand. | 8.10 | [09](../09-Modularization/README.md#-calling-a-function-module-via-rfc-destination) |
| **BAPIs** | Many remain the supported, released write interface for their business object. Prefer them over anything you would write yourself. | 6.9, 7.11 | [15](../15-BAPIs/README.md) |
| **Classic exceptions** (`EXCEPTIONS`, `sy-subrc`) | Raised by every existing function module, and the only exception handling RFC supports. Do not define new ones outside RFC. | 6.1, 6.9 | [18](../18-Debugging/README.md) |
| **Selection screens** | The standard input mechanism for on-premise reports. `SELECT-OPTIONS` and range tables have no direct modern equivalent. | — | [12](../12-Selection-Screens/README.md) |
| **Dynpro (PBO/PAI)** | Every classic transaction is built on it. You cannot maintain SAP GUI applications without it. | — | [12](../12-Selection-Screens/README.md#-custom-screens-dynpros) |
| **`CL_GUI_ALV_GRID`** | Still the only on-premise option for an editable, event-rich grid inside a dynpro. | — | [13](../13-ALV/README.md) |
| **`REUSE_ALV_*`** | Not the choice for new code, but present in thousands of existing reports you will be asked to change. | — | [13](../13-ALV/README.md) |
| **Classical reports (`WRITE`) and classic background jobs (`JOB_OPEN`, `SUBMIT … VIA JOB`, `JOB_CLOSE`)** | Background jobs, spool output, quick internal tools. The job function modules are not in SAP's release lists; ABAP for Cloud Development uses application jobs. | — | [11](../11-Classical-Reports/README.md) |
| **BDC / `CALL TRANSACTION`** | The practical fallback for mass loads into transactions with no API. A last resort — but a real one. Always with an explicit authority addition. | 8.9 | [14](../14-Function-Modules/README.md) |
| **Classic BAdIs, enhancement points** | The extension mechanism holding most existing customer logic. | — | [16](../16-BADIs/README.md), [17](../17-Enhancements/README.md) |
| **`TABLES`** | Not allowed in classes, but still **required** for dynpro and selection-screen structures such as `SSCRFIELDS`. Only the variant `TABLES *` is obsolete. | — | [12](../12-Selection-Screens/README.md) |
| **Control-break processing (`AT NEW`, `AT END OF`)** | Found in most existing aggregation loops. It needs a table sorted by the control field and fields to its left, and no restricting `WHERE` on the same `LOOP`. New code groups with `LOOP AT … GROUP BY`. | — | [06](../06-Loops/README.md#control-breaks-at-new--at-end-of) |
| **`FOR ALL ENTRIES`** | Not obsolete. Joins and subqueries are usually better, but FAE remains the right tool when the driver set comes from ABAP. | 7.4 | [08](../08-Open-SQL/README.md#-for-all-entries-in) |
| **ABAP Memory** (`EXPORT`/`IMPORT … TO`/`FROM MEMORY ID`, named parameters) | Legitimate for `SUBMIT`-based decoupling between programs of one call sequence. Not classified as obsolete in the named form; the short forms are (see the legacy table). | — | [19](../19-Performance/README.md#-abap-memory--passing-data-between-programs) |
| **Dynamic programming** (`ASSIGN`, RTTS, dynamic SQL) | Powerful and necessary for generic frameworks — and security-sensitive. | 8.4 | [07](../07-Internal-Tables/README.md), [11](../11-Classical-Reports/README.md) |
| **Prefix notation** (`lv_`, `lt_`, `iv_` …) | Everywhere in existing code, so it must be read fluently. New code uses Clean ABAP names; a change inside a prefixed object keeps that object's style. | 2.1, 2.5 | [20](../20-Best-Practices/README.md#-reading-classic-prefix-notation) |
| **`CHECK` outside the start of a method** | Common in existing loops and processing blocks. Its effect depends on where it stands, so new code uses `IF … RETURN` and, in loops, `IF` with `CONTINUE`. | 3.17 | [05](../05-Control-Statements/README.md) |
| **BCS (`CL_BCS`, `CL_DOCUMENT_BCS`, address classes)** | The mail API of existing Standard ABAP code, monitored in `SOST`. SAP's object classification lists it as a classic API with `CL_BCS_MAIL_MESSAGE` as successor; not released for ABAP for Cloud Development. | 7.10 | [24](../24-Mail/README.md#-sending-mail-with-bcs) |
| **Frontend file transfer (`CL_GUI_FRONTEND_SERVICES`, `GUI_UPLOAD`, `GUI_DOWNLOAD`)** | The way dialog programs exchange files with the user's PC; needs SAP GUI, so it fails in background jobs. SAP's object classification lists the class and both function modules as classic APIs; not released for ABAP for Cloud Development. New code uses the class's methods; the released `XCO_CP_XLSX` reads and writes `.xlsx` content *(VERSION-DEPENDENT in Standard ABAP)*. | 8.7 | [11](../11-Classical-Reports/README.md#-files-on-the-users-pc-presentation-server) |
| **Excel and server-file function modules (`TEXT_CONVERT_XLS_TO_SAP`, `UPLOAD_XLS_FILE_2_ITAB`, `ALSM_EXCEL_TO_INTERNAL_TABLE`, `ARCHIVFILE_SERVER_TO_CLIENT`, `ARCHIVFILE_CLIENT_TO_SERVER`)** | Found in many existing upload and download programs. SAP's lists neither release nor classify them. The Excel modules need SAP GUI and fail in background jobs; the `ARCHIVFILE_*` modules check paths against an ArchiveLink logical file name. New code uses `cl_gui_frontend_services`, `OPEN DATASET` with logical file names, and `XCO_CP_XLSX` for `.xlsx` content. | 8.7 | [11](../11-Classical-Reports/README.md#moving-a-file-between-the-application-server-and-the-pc) |
| **Classic HTTP client and ICF handler (`CL_HTTP_CLIENT`, `IF_HTTP_EXTENSION`)** | The HTTP APIs of existing Standard ABAP code. SAP's object classification lists them as classic APIs; `IF_HTTP_CLIENT`, `IF_HTTP_REQUEST` and `IF_HTTP_RESPONSE` are classified not to be released, with the `IF_WEB_HTTP_*` objects as successors. | 8.5, 8.13 | [25](../25-HTTP-REST/README.md#-calling-an-http-service-in-standard-abap) |
| **Generated `ENQUEUE_`/`DEQUEUE_` function modules** | Called by most existing code that locks. Not in SAP's list of released objects; ABAP for Cloud Development uses `IF_ABAP_LOCK_OBJECT`, which calls them underneath. | 7.12, 7.18 | [27](../27-Lock-Objects/README.md#-calling-the-lock-enqueue_-and-dequeue_) |
| **Classic REST library (`CL_REST_HTTP_HANDLER`, `CL_REST_RESOURCE`)** | Found in many existing services. Listed as a classic API by SAP, without a named successor; not released for ABAP for Cloud Development. | 8.13 | [25](../25-HTTP-REST/README.md#-providing-an-http-service) |
| **Table maintenance generator, `SM30`, maintenance views and view clusters** | The way Standard ABAP lets users maintain Customizing; found for almost every custom setting table. Custom logic goes into event routines, which must be `FORM`s; keep them thin and free of commits. SAP's object classification lists `VIEW_MAINTENANCE_CALL` and `VIEWCLUSTER_MAINTENANCE_CALL` as classic APIs; not released for ABAP for Cloud Development. | 7.17, 8.14 | [26](../26-Maintenance-Views/README.md) |
| **Adobe forms through `SFP` and the `FP_*` function modules** | How Standard ABAP prints documents and creates PDFs; requires Adobe Document Services. SAP's object classification lists `FP_JOB_OPEN`, `FP_JOB_CLOSE` and `FP_FUNCTION_MODULE_NAME` as classic APIs; not released for ABAP for Cloud Development. | 5.13, 8.15 | [28](../28-Adobe-Forms/README.md#-calling-a-form-in-standard-abap) |
| **SAP Business Workflow (`SWDD`, BOR, `IF_WORKFLOW`, `SAP_WAPI_*`)** | Runs the approval and follow-up processes of many existing systems; flexible workflow serves SAP S/4HANA applications. SAP's object classification lists `IF_WORKFLOW`, `BI_OBJECT`, `BI_PERSISTENT`, the `SAP_WAPI_*` and `SWO_*` modules as classic APIs; not released for ABAP for Cloud Development. | 5.14, 7.20, 8.16 | [31](../31-Business-Workflow/README.md) |
| **IDoc and ALE (`WE*`, `BD*`, `MASTER_IDOC_DISTRIBUTE`, inbound function modules)** | Asynchronous document exchange between SAP systems and with EDI partners in many existing landscapes. SAP's object classification lists the IDoc and ALE function modules as classic APIs; none is released for ABAP for Cloud Development. | 7.21 | [32](../32-IDoc-ALE/README.md) |
| **Smart Forms and SAPscript** | The print forms of many existing programs. SAP's object classification lists `SSF_FUNCTION_MODULE_NAME` and `OPEN_FORM` as classic APIs, like the `FP_*` modules; this guide does not use them for new forms. Not released for ABAP for Cloud Development. | — | [28](../28-Adobe-Forms/README.md#-smart-forms-and-sapscript) |
| **Dictionary database, projection, maintenance and help views** | Found in many existing systems; maintenance views carry the generated table maintenance. The ABAP Keyword Documentation does not call them obsolete but says CDS entities replace data modelling with Dictionary views; new views are CDS view entities (CDSGuide). | 7.2 | [33](../33-ABAP-Dictionary/README.md#-classic-dictionary-views), [26](../26-Maintenance-Views/README.md) |
| **Append structures and customizing includes on SAP tables** | The modification-free way of adding fields to SAP tables in Standard ABAP; adjusted at every upgrade. ABAP for Cloud Development extends only tables and structures released with C0 *(VERSION-DEPENDENT)*. | 7.23 | [33](../33-ABAP-Dictionary/README.md#-enhancement-categories-appends-and-extension-includes), [17](../17-Enhancements/README.md) |
| **Number range and change document function modules (`NUMBER_GET_NEXT`, `NUMBER_RANGE_*`, `CHANGEDOCUMENT_*`)** | Called by most existing code that numbers or logs documents. SAP classifies them as not to be released and names `CL_NUMBERRANGE_RUNTIME`, `CL_NUMBERRANGE_INTERVALS`, `CL_NUMBERRANGE_OBJECTS`, `CL_CHDO_WRITE_TOOLS` and `CL_CHDO_READ_TOOLS` as successors; the tables `CDHDR` and `CDPOS` are not to be released either. | 7.25, 7.26 | [35](../35-Number-Ranges-Change-Documents/README.md) |
| **`CREATE OBJECT`** | Not obsolete and found in most existing code. New code uses `NEW`. | 3.6 | [10](../10-Objects/README.md) |
| **Length in parentheses** (`DATA text(10) TYPE c`) | Not classified as obsolete. The ABAP Keyword Documentation recommends `LENGTH` for legibility, so new code writes `DATA text TYPE c LENGTH 10`. Only length specifications for `d`, `f`, `i` and `t` are obsolete. | 3.16 | [02](../02-Data-Types/README.md) |
| **Test seams** | A bridge for testing legacy code that cannot take a dependency yet, not a design for new code. | 10.7 | [22](../22-ABAP-Unit/README.md#-test-seams-for-legacy-code), [20](../20-Best-Practices/README.md#-refactoring-legacy-code) |
| **`*&` program header block** | Found at the top of many existing programs. New code states its purpose in a comment or ABAP Doc; the version history records author and date. | 11.4, 11.6 | [20](../20-Best-Practices/README.md#-comments-abap-doc-and-program-headers) |

## 🕰️ Legacy / Historical Reference

Superseded, but preserved in this guide because you will meet all of it. Knowing *why* each was replaced is more useful than knowing that it was. Entries marked **obsolete** are classified that way by the ABAP Keyword Documentation; the others are the guide's own classification.

| Technology | Superseded by | Why it was replaced | Rules |
|---|---|---|---|
| **`FORM` / `PERFORM`** (obsolete) | Methods | No encapsulation, weak or absent parameter typing, no interfaces, no polymorphism. The one exception is the event routines of a generated maintenance dialog, which the framework calls only as `FORM`s (classic table above, [26](../26-Maintenance-Views/README.md)). | 3.16 |
| **Macros (`DEFINE`)** | Methods or expressions | Text substitution before compilation: no context, no signature, and the debugger cannot step through them. Not classified as obsolete; the ABAP Programming Guidelines allow them only in exceptional cases. | 3.19 |
| **Header-line tables / `OCCURS`** (obsolete) | Explicit work areas | The table and its work area share a name, which makes code ambiguous to read and impossible to use in ABAP Objects contexts. | 3.16 |
| **`MOVE a TO b`** (obsolete) | `b = a` | The assignment operator is shorter and works in expressions. | 3.16 |
| **`EXPORT`/`IMPORT` without parameter names, `… TO MEMORY` / `FREE MEMORY` without `ID`** (obsolete) | `EXPORT p1 = dobj1 … TO MEMORY ID id`, `FREE MEMORY ID id` | Without names each object is stored under its own name, which is error-prone; without an ID, every export overwrites the same anonymous area. | 3.16 |
| **`REFRESH itab`** (obsolete) | `CLEAR itab` | `CLEAR` does the same for a table without a header line. | 3.16 |
| **Static `CALL METHOD`** (obsolete) | Functional method call | A functional call can be used in expressions and reads like a function. | 3.15 |
| **Host variables without `@`** (obsolete) | Strict ABAP SQL with `@` | The strict syntax is checked more thoroughly and separates ABAP data from columns. | 7.1 |
| **`CLIENT SPECIFIED`** (obsolete) | `USING CLIENT` / `USING [ALL] CLIENTS` | Implicit client handling is the default; cross-client access must be explicit. | 7.8 |
| **`CALL TRANSACTION` without `WITH`/`WITHOUT AUTHORITY-CHECK`** (obsolete) | `WITH AUTHORITY-CHECK` | The call should state whether the user's authorization is checked. | 8.9 |
| **Pseudo comments for the extended program check (`"#EC …`)** (obsolete) | Pragmas (`##…`) | Pragmas are checked by the compiler and tied to a specific check. | 11.5 |
| **Pseudo comments for test classes (`"#AU Risk_Level`, `"#AU Duration`)** (obsolete) | The additions `RISK LEVEL` and `DURATION` of `CLASS … FOR TESTING` | The additions are real syntax; a misspelt pseudo comment only produces a warning when the tests run. Existing pseudo comments still take effect. | 10.2 |
| **`SEARCH`** (obsolete) | `FIND` | `FIND` offers match offset, length, line and regular-expression support, and is far clearer about what it did. | 3.16 |
| **`REPLACE f1 WITH f2 INTO g`** (obsolete) | `REPLACE ... IN ...`, `replace( )` | The short form's operand order is unmemorable and its behaviour surprising. | 3.16 |
| **`REGEX` addition** (POSIX syntax, obsolete) | `PCRE` addition *(VERSION-DEPENDENT)* | A more complete and standard regular-expression syntax. Verify availability on your release. | 3.16 |
| **`TYPE-POOLS`** (obsolete) | Nothing — no longer required | The statement is checked for syntax but otherwise ignored. | 3.16 |
| **`END-OF-SELECTION`** (obsolete) | No replacement needed; process in `START-OF-SELECTION` | Intended only for programs linked to a logical database; without one it is raised directly after `START-OF-SELECTION`. | 3.16 |
| **User exits (`USEREXIT_*`)** | BAdIs, enhancement points | You edit a delivered include, so it carries modification-like upgrade cost. | — |
| **Customer exits (SMOD/CMOD)** (obsolete) | BAdIs | One active project per enhancement; procedural; no filtering. The ABAP Keyword Documentation lists `CALL CUSTOMER-FUNCTION` among the obsolete calls and names the Enhancement Framework and `CALL BADI` instead. | — |
| **Modifications (access key)** | Any of the above | Every upgrade becomes an adjustment project. | — |
| **Reading domain fixed values from `DD07L`/`DD07T` or with `DD_DOMVALUES_GET`** | RTTS (`get_ddic_fixed_values`) | RTTS reads the fixed values through the data element's own type description, without a table read or a function module call. | — |
| **Frontend function modules `WS_FILENAME_GET`, `WS_UPLOAD`, `WS_DOWNLOAD`, `UPLOAD`** | Methods of `cl_gui_frontend_services` | One class covers the file dialogs and the transfer, with a typed signature and one exception per failure. | — |
| **OLE automation (`ole2_object`)** | Server-side file generation | Requires SAP GUI for Windows on the user's desktop; fails in background jobs and over RFC. | — |
| **`SO_NEW_DOCUMENT_SEND_API1`, `SO_NEW_DOCUMENT_ATT_SEND_API1`, `SO_DOCUMENT_SEND_API1`** | BCS, or the mail API `CL_BCS_MAIL_MESSAGE` | Tables of header, body and packing-list lines instead of typed objects; classic exceptions; a parameter that commits inside the call. SAP lists them as classic APIs with `CL_BCS_MAIL_MESSAGE` as successor. | 7.10 |
| **Dictionary external views** (obsolete) | No replacement in this guide | They belonged to SAP HANA XS classic; the ABAP Keyword Documentation lists them as obsolete, and they are not supported on SAP HANA Cloud. | — |
| **`SELECT ... ENDSELECT`** row by row | `SELECT ... INTO TABLE` | Row-by-row round trips to the database. `PACKAGE SIZE` with `ENDSELECT` for very large volumes remains accepted. | 9.7 |

> 💡 **Historical knowledge has real value.** When you are debugging a twelve-year-old pricing routine at two in the morning, being fluent in header lines and `PERFORM ... USING` is worth considerably more than knowing the newest constructor expression. Keep both.

## ☁️ What Changes Under ABAP Cloud

> **Lifecycle:** `ABAP CLOUD / MODERN CONTEXT`. This section explains the *shape* of the change; it does not attempt a compatibility matrix, because every row of such a matrix would need verifying against a specific release.

**The three things that actually change:**

1. **A restricted ABAP language version.** Every ABAP program and many other repository objects carry an ABAP language version. The ABAP Keyword Documentation names Standard ABAP (unrestricted), ABAP for Cloud Development, and ABAP for Key Users. ABAP for Cloud Development covers a subset of the language, and the syntax check enforces it — see [Rule 1.1](../docs/ABAP-Development-Rules.md#11-know-the-language-version-of-every-object-you-change).

2. **You may only use *released* APIs.** In Standard ABAP you can call almost any SAP object you can find. In ABAP for Cloud Development you may only use objects released for that language version — in general with the release contract C1 — plus objects of your own software component. A released object has the release state *Released* or *Deprecated*; a deprecated one names its successor where one exists. An object existing is no longer the same as an object being usable — see [Rules 1.2](../docs/ABAP-Development-Rules.md#12-when-targeting-abap-for-cloud-development-use-only-released-apis) and [1.3](../docs/ABAP-Development-Rules.md#13-in-standard-abap-prefer-a-released-api-over-an-unreleased-one-when-both-exist).

3. **Extension happens at defined extension points.** You extend through released BAdIs, released APIs, and the defined extensibility options. According to the ABAP Keyword Documentation, only released APIs can be used or extended. This is the practical content of "keep the core clean". The extensibility options themselves are described in SAP's extensibility documentation on the [SAP Help Portal](https://help.sap.com/).

**What this means for the technologies in this guide:**

- **Not allowed in ABAP for Cloud Development:** dynpro statements, classical list output (`WRITE`), selection screens (`PARAMETERS`, `SELECT-OPTIONS`), `CALL TRANSACTION` and therefore BDC, macros (`DEFINE`), and header-line tables (`WITH HEADER LINE`, `OCCURS`). These belong to the on-premise model.
- **`FORM` / `PERFORM`:** obsolete; technically allowed in ABAP for Cloud Development; not written in new code.
- **`REUSE_ALV_*` and `CL_GUI_ALV_GRID`:** these are APIs, not statements, so the language version alone does not decide. `CL_GUI_ALV_GRID` and `CL_SALV_TABLE` are not in the list of released APIs of the ABAP Keyword Documentation *(VERSION-DEPENDENT: the list changes with the release)*. SAP's release information for the SAP BTP ABAP environment and for Standard ABAP lists no `REUSE_ALV_*` function module as released, and SAP's object classification lists some of them, such as `REUSE_ALV_COMMENTARY_WRITE`, as classic APIs.
- **HTTP:** the classic client objects (`IF_HTTP_CLIENT`, `IF_HTTP_REQUEST`, `IF_HTTP_RESPONSE`, `CL_HTTP_UTILITY`) are classified as not to be released; the released `CL_WEB_HTTP_CLIENT_MANAGER`, `IF_WEB_HTTP_*` and `CL_HTTP_DESTINATION_PROVIDER` replace them, and inbound services use `IF_HTTP_SERVICE_EXTENSION` ([25-HTTP-REST](../25-HTTP-REST/README.md#-calling-an-http-service-in-abap-for-cloud-development)).
- **Mail:** the BCS classes (`CL_BCS`, `CL_DOCUMENT_BCS`, `CL_CAM_ADDRESS_BCS`, `CL_SAPUSER_BCS`, `CX_BCS`) are classified as not to be released; the released mail API `CL_BCS_MAIL_MESSAGE` with `CX_BCS_MAIL` replaces them ([24-Mail](../24-Mail/README.md#-sending-mail-with-the-mail-api)).
- **Locks:** lock objects are created in ADT and called through the released `CL_ABAP_LOCK_OBJECT_FACTORY` and `IF_ABAP_LOCK_OBJECT`; in RAP the framework locks through the behavior definition ([27-Lock-Objects](../27-Lock-Objects/README.md#-the-released-lock-api)).
- **Table maintenance:** there is no generated dialog and no `SM30`; Customizing is maintained through a business configuration maintenance object and a RAP business object, with the released `MBC_CP_API` recording the entries for transport ([26-Maintenance-Views](../26-Maintenance-Views/README.md#-business-configuration-maintenance-in-abap-for-cloud-development)).
- **Forms:** there is no `SFP` and no `FP_*` module; the released `CL_FP_FORM_READER`, `CL_FP_FDP_SERVICES` and `CL_FP_ADS_UTIL` read a form template and its data and render the PDF ([28-Adobe-Forms](../28-Adobe-Forms/README.md#-forms-in-abap-for-cloud-development)).
- **Workflow:** there is no Workflow Builder, no BOR and no released `IF_WORKFLOW`; processes run in SAP Build Process Automation, started through the released `IF_SWF_CPWF_API` or a trigger, and RAP business objects raise business events ([31-Business-Workflow](../31-Business-Workflow/README.md#-abap-for-cloud-development-what-replaces-classic-workflow)).
- **Background jobs:** `JOB_OPEN`, `JOB_CLOSE` and `SUBMIT … VIA JOB` give way to application jobs, whose interfaces and scheduling API `CL_APJ_RT_API` are released ([11-Classical-Reports](../11-Classical-Reports/README.md#application-jobs)).
- **Dictionary:** data elements, structures, tables and appends on own tables work in ABAP for Cloud Development; SAP's tables are not released, and only tables and structures released with C0 can be extended. Domains, table types, search helps and Dictionary views of your own are still open ([33-ABAP-Dictionary](../33-ABAP-Dictionary/README.md#-the-dictionary-in-abap-for-cloud-development)).
- **Number ranges and change documents:** number range objects and change document objects are created in ADT, and the `CL_NUMBERRANGE_*` and `CL_CHDO_*` classes are released ([35-Number-Ranges-Change-Documents](../35-Number-Ranges-Change-Documents/README.md#-abap-for-cloud-development-and-rap)).
- **IDoc:** no IDoc API is released; integration uses released APIs, business events and SAP Integration Suite ([32-IDoc-ALE](../32-IDoc-ALE/README.md#-abap-for-cloud-development-and-sap-s4hana-cloud)).
- **Checkpoint statements:** `BREAK-POINT` and `LOG-POINT` are not allowed in ABAP for Cloud Development; `ASSERT`, `RAISE SHORTDUMP` and `THROW SHORTDUMP` are, according to the overview of language elements per language version in the [ABAP Keyword Documentation](https://help.sap.com/doc/abapdocu_latest_index_htm/latest/en-US/index.htm) *(VERSION-DEPENDENT)*. See [23-Debugging-Troubleshooting](../23-Debugging-Troubleshooting/README.md).
- **Carries over:** ABAP Objects, modern expressions and modern ABAP SQL. Individual additions can still differ, so check the language-element list for your release.
- **Direct access to SAP standard tables** is replaced by released APIs, for example released CDS views ([Rule 7.2](../docs/ABAP-Development-Rules.md#72-read-through-released-cds-views-where-they-exist)).

**How to check, rather than guess:**

- Run ATC with the check variant `ABAP_CLOUD_READINESS`, which is itself a released object. Call code cloud-ready only after that check or a compile under ABAP for Cloud Development passed — see [Rules 1.5](../docs/ABAP-Development-Rules.md#15-never-call-code-cloud-ready-unless-it-was-checked) and [13.3](../docs/ABAP-Development-Rules.md#133-run-the-cloud-readiness-check-wherever-section-1-applies).
- Look up an object's release state and successor before designing around it. The program `ABAP_DOCU_RELEASED_APIS` lists the released objects of a system. Outside the system, SAP publishes the **Cloudification Repository** on GitHub, [SAP/abap-atc-cr-cv-s4hc](https://github.com/SAP/abap-atc-cr-cv-s4hc): files with the released APIs of SAP Cloud ERP and SAP Cloud ERP Private, the objects that are not released together with their successors, and a list of classic APIs. ATC reads these files in its cloud readiness and clean core checks, and the repository links a viewer for searching them *(VERSION-DEPENDENT: read on 2026-12-06)*.
- Exempt an ATC finding only with a written reason ([Rule 13.2](../docs/ABAP-Development-Rules.md#132-fix-every-atc-finding-or-exempt-it-with-a-written-reason)).

> ⚠️ **Migration is an architecture question, not a syntax question.** The work is not "translate this statement into a newer one". It is: *what is this code actually for, is there a released interface that does it, and if there is not, what is the supported extension point?* Sometimes the answer is that the functionality moves somewhere else entirely. Budget accordingly.

> 📝 **Verify before you commit to anything specific.** Which APIs are released, and what a given ABAP language version permits, both depend on your release and change over time. Check the ABAP Keyword Documentation and the released-API information for your target system. This chapter deliberately states no release numbers.

## 🧼 Clean Core and Extensibility Options

> **Lifecycle:** `ABAP CLOUD / MODERN CONTEXT`. Clean core is SAP's name for keeping custom code apart from SAP's code, so that SAP can update the system without breaking the extensions. The ABAP side of it is the language version and the released APIs described above.

> ⚠️ **VERSION-DEPENDENT: SAP's extensibility model.** SAP describes three kinds of extensibility for SAP S/4HANA: key-user, developer and side-by-side extensibility. The names come from SAP's course on clean core extensibility; SAP's own definition of clean core, its rules for each kind and the products in which each kind is offered change over time and are on SAP's pages in the [SAP Help Portal](https://help.sap.com/) **[verify: SAP's current definition of clean core and of the three kinds of extensibility]**.

**What "clean" means for code you write.** An extension stays clean when it reaches SAP's code only through two kinds of released objects: released APIs that it calls, and released extension points that it implements. Everything else counts as a dependency that an SAP update may break:

- a modification of an SAP object;
- a user exit, an implicit enhancement or an enhancement point in SAP code ([17-Enhancements](../17-Enhancements/README.md));
- a call to an SAP object that is not released, or a direct read of an SAP table.

Each of these still works in Standard ABAP. Clean core does not forbid them there; it counts them as debt that has to be checked at every upgrade.

### Developer Extensibility

Developer extensibility is extension with ABAP code in ADT, under the rules of ABAP Cloud. Three things make it work, and this guide describes each of them where it applies:

| Element | What it means | Where in this guide |
|---|---|---|
| **The language version** | The extension is written in ABAP for Cloud Development. According to the ABAP Keyword Documentation, the version is set for each repository object, either explicitly or derived from its package or software component, and it limits the language to a subset. | [Rule 1.1](../docs/ABAP-Development-Rules.md#11-know-the-language-version-of-every-object-you-change), [29-Transport-Quality-Gates](../29-Transport-Quality-Gates/README.md#clean-core-development-in-standard-abap) |
| **Released APIs** | The extension calls SAP objects only if they are released for that version. According to the ABAP Keyword Documentation, a released API needs the release contract C1 (use system-internally) and visibility for ABAP for Cloud Development; objects of the extension's own software component can always be used. | [What Changes Under ABAP Cloud](#-what-changes-under-abap-cloud), [Rule 1.2](../docs/ABAP-Development-Rules.md#12-when-targeting-abap-for-cloud-development-use-only-released-apis) |
| **Released BAdIs** | Custom logic in an SAP process goes into the implementation of a released BAdI. According to the ABAP Keyword Documentation, the release contract C0 (extend) marks such extension points and can be made visible for ABAP for Cloud Development. BAdI enhancement implementations were listed as creatable objects in ADT on both systems used for this guide. | [16-BADIs](../16-BADIs/README.md), [17-Enhancements](../17-Enhancements/README.md#-under-abap-cloud) |

Two further release contracts matter at the edges. C2 (use as remote API) marks APIs that another system calls, which is what side-by-side extensions rely on. C3 (manage configuration content) covers configuration content. The program `ABAP_DOCU_RELEASED_APIS` lists the classified objects of a system.

According to the ABAP Keyword Documentation, ABAP Cloud is developed only in ADT, not in SAP GUI ([30-Tools-AI-Assistance](../30-Tools-AI-Assistance/README.md)). Whether an object keeps to the rules is shown by ATC with the check variants `ABAP_CLOUD_DEVELOPMENT_DEFAULT` and `ABAP_CLOUD_READINESS`, which are both released ([29-Transport-Quality-Gates](../29-Transport-Quality-Gates/README.md#-atc-checks-variants-and-exemptions)).

### Key-User and Side-by-Side Extensibility

Both are outside the scope of this guide; it names them so that the boundary is clear. SAP's course [Practicing Clean Core Extensibility for SAP S/4HANA Cloud](https://learning.sap.com/courses/practicing-clean-core-extensibility-for-sap-s-4hana-cloud) introduces the extensibility model:

- **Key-user extensibility** is meant for people who know the business process rather than ABAP: custom fields, custom logic in prepared places and similar adaptations, made in SAP Fiori apps instead of ADT **[verify: how key-user extensibility is done and which apps offer it]**. The ABAP Keyword Documentation lists ABAP for Key Users as a third language version for the code written there.
- **Side-by-side extensibility** runs outside the SAP S/4HANA system, for example in the SAP BTP ABAP environment, and reaches SAP S/4HANA through its remote APIs, the objects with release contract C2 **[verify: SAP's description of side-by-side extensibility, including events]**. Code written in the SAP BTP ABAP environment follows the same rules as developer extensibility.

### Clean Core Levels A to D

> ⚠️ **VERSION-DEPENDENT: SAP's clean core levels.** Read on 2026-12-06 in two lessons of SAP's course "Practicing Clean Core Extensibility for SAP S/4HANA Cloud": [Exploring Clean Core Extensibility Best Practices](https://learning.sap.com/courses/practicing-clean-core-extensibility-for-sap-s-4hana-cloud/explaining-extensibility-model-best-practices_e290f382-800e-40ef-a203-85a13115f487) and [Setting Up For Clean Core Development](https://learning.sap.com/courses/practicing-clean-core-extensibility-for-sap-s-4hana-cloud/creating-tier-2-cloud-apis_a75bf2cd-815c-42bb-8d3b-2bba4931ecad). SAP's ABAP extensibility guide of August 2025, which introduced the levels, could not be read for this chapter **[verify: the level definitions in SAP's current ABAP extensibility guide]**.

SAP rates every extension on a scale from A to D, by the kinds of SAP objects it uses. The lessons describe the scale for SAP S/4HANA Cloud Private Edition and say that level A matches the way SAP S/4HANA Cloud Public Edition is extended.

| Level | What the extension uses | ATC finding in the variant the lessons describe |
|---|---|---|
| **A** | Only released APIs and released extension points: ABAP Cloud, in the system or side by side | none |
| **B** | Also classic APIs, the SAP objects that SAP classifies for use in classic ABAP, such as BAPIs or `CL_GUI_ALV_GRID`; code in Standard ABAP | priority 3, information |
| **C** | Also internal SAP objects that are neither released nor classified as classic APIs, such as internal function modules or reads of SAP tables | priority 2, warning |
| **D** | Objects and techniques SAP does not recommend: modifications, implicit enhancements, writes to SAP tables, and objects classified as `noAPI` | priority 1, error |

- **The lowest level counts.** According to the lessons, an extension is rated by the lowest-rated object or technique it uses.
- **Levels can move.** SAP can reclassify an internal object as a classic API or as not recommended, which moves the extensions that use it to level B or D.
- **Software components:** the lessons map software components in ABAP Cloud to level A and classic ones to levels B, C and D. The authorization object `S_ABPLNGVS` can keep developers to ABAP for Cloud Development, that is, to level A.
- **ATC:** the lessons name no SAP variant for the levels. They describe a team variant: a copy of `ABAP_CLOUD_DEVELOPMENT_DEFAULT` with the checks for allowed SAP enhancement technologies, usage of APIs, critical statements and customer modifications added. Other sources name a delivered variant `ABAP_CLEAN_CORE_DEVELOPMENT` **[verify: whether your system delivers a clean core check variant, and its name]**. The classification of each SAP object, such as classic API or `noAPI`, comes from SAP's Cloudification Repository ([What Changes Under ABAP Cloud](#-what-changes-under-abap-cloud)).

> 📝 **Three tiers, the earlier model.** Before the levels, SAP described a three-tier extensibility model: tier 1 ABAP Cloud, tier 2 classic APIs made usable for ABAP Cloud through released wrappers, and tier 3 classic ABAP. According to the lessons, the levels replace the tiers, and code built under the tier guidance does not have to be migrated. The on-premise system used for this guide still delivers an ATC check variant `ABAP_CLOUD_DEVELOPMENT_3TIER`, whose description names the three-tier model.

Adapting existing custom code to these rules is a separate task with its own tools; see [29-Transport-Quality-Gates](../29-Transport-Quality-Gates/README.md#adapting-custom-code-usage-data-and-readiness-checks).

## 🔀 Decision Table

| Scenario | What to preserve / understand | Preferred direction | Notes |
|---|---|---|---|
| **Maintaining an existing classic on-premise application** | The existing style. Read `FORM`s, macros, header lines and dynpro fluently. | Leave working code alone. Improve what you touch: type a parameter, extract a method, fix a real defect. Keep the object's naming style ([Rule 2.5](../docs/ABAP-Development-Rules.md#25-in-legacy-code-keep-naming-consistent-within-a-development-object)) and format only what you changed ([Rule 12.3](../docs/ABAP-Development-Rules.md#123-format-with-the-abap-formatter-and-the-teams-settings-before-activating)). | A "modernisation" that changes nothing functional is pure regression risk. Don't. |
| **New development on-premise** | Where the surrounding code sits, so your new code fits its neighbours. | ABAP Objects, Clean ABAP names, modern expressions, modern ABAP SQL, explicit transaction ownership, explicit authorization checks, ABAP Unit tests. | Use SALV unless you genuinely need an editable grid. |
| **Existing BAPI-based integration** | The BAPI protocol: `BAPIRET2` handling, `BAPI_TRANSACTION_COMMIT`/`ROLLBACK`, caller-owned LUW. | Keep the BAPI. Wrap it in a class if the calling code needs a cleaner interface. | Check whether the BAPI is released before assuming it is available in a cloud context. |
| **Maintaining a SAP GUI transaction (dynpro)** | PBO/PAI, the Screen Painter, `MODIF ID` and `LOOP AT SCREEN`, and the split between flow logic and ABAP source. | Keep it. Move business logic out of modules into classes so it becomes testable and reusable. | Thinning the modules is valuable even when the screen stays exactly as it is. |
| **Building an ABAP Cloud extension** | Why the classic API exists and what business rules it enforces — you still need to know what you are replacing. | A released API or a released extension point. Fiori/UI5 over OData for the UI. | If no released interface exists, that is a genuine finding to raise, not a gap to work around. |
| **Reviewing someone else's code** | All of the above. | Ask whether each classic construct is *deliberate* or *habitual*, and use the [Chapter 20 checklist](../20-Best-Practices/README.md#-best-practices). | "It's old" is not a review finding. "It's wrong", "it's unsafe", or "it's not the supported interface" are. |

## 🚧 Scope Boundary

**ABAPGuide is an ABAP engineering reference.** It covers the language, its data access, the classic UI and extensibility technologies, the modern expression and SQL syntax that came in with the 7.40 generation, and ABAP Unit — as those things are actually used in productive landscapes.

It is **not**:

- a RAP course — behaviour definitions, EML, managed and unmanaged scenarios are not covered;
- a CDS course — view entities, associations and annotations are not covered; see [CDSGuide](https://github.com/serhatmercan/CDSGuide);
- an AMDP or code-pushdown guide;
- an ABAP Cloud migration handbook — [What Changes Under ABAP Cloud](#-what-changes-under-abap-cloud) sets out the boundary and stops there;
- a substitute for SAP's official documentation. For anything version-sensitive, the [ABAP Keyword Documentation](https://help.sap.com/doc/abapdocu_latest_index_htm/latest/en-US/index.htm) is the authority.

Stating this plainly is deliberate. A reference that is honest about its edges is more useful than one that gestures at everything — and the material this guide *does* cover is the material most SAP landscapes are actually built from.

## ✅ Best Practices

- Call a construct obsolete only when the ABAP Keyword Documentation does, and use its wording — [Rule 3.16](../docs/ABAP-Development-Rules.md#316-do-not-write-statements-the-abap-keyword-documentation-classifies-as-obsolete).
- Modernise code when you change it anyway, not as a project of its own — [Rule 0.2](../docs/ABAP-Development-Rules.md#02-apply-the-rules-to-new-and-modified-code-in-every-abap-side-guide).
- Check an object's release state and successor before designing around it — [Rule 1.2](../docs/ABAP-Development-Rules.md#12-when-targeting-abap-for-cloud-development-use-only-released-apis).
- State the target language version wherever an example's validity depends on it — [Rule 1.4](../docs/ABAP-Development-Rules.md#14-state-the-target-language-version-when-it-matters).
- Call code cloud-ready or checked only after the check ran, and record it — [Rules 1.5](../docs/ABAP-Development-Rules.md#15-never-call-code-cloud-ready-unless-it-was-checked) and [13.5](../docs/ABAP-Development-Rules.md#135-claim-a-check-in-the-guides-only-after-it-ran-and-record-it).
- When a classification changes, update this chapter's tables together with the chapter that uses the label.
- Extend through released APIs and released BAdIs, and count every other dependency on SAP code as upgrade debt — [Clean Core and Extensibility Options](#-clean-core-and-extensibility-options).

## ⚠️ Common Mistakes

- Calling something "obsolete" or "deprecated" that the documentation does not, such as macros or the length in parentheses.
- Rewriting working code only to use newer syntax.
- Assuming an SAP object is usable in ABAP for Cloud Development because it exists in the system.
- Treating "S/4HANA" and "ABAP Cloud" as the same thing; the restriction comes from the ABAP language version of the object.
- Concluding from the language-element list alone that an API is available; statements and released APIs are checked separately.
- Calling an extension clean because it is written in modern syntax, while it calls unreleased SAP objects or sits in an implicit enhancement.

## 🎤 Interview & Review Checkpoints

- Explain the five lifecycle labels, and why the guide avoids the word "deprecated" except for the release state of an API.
- Explain the difference between a release and an ABAP language version, and name the three language versions.
- Explain what a release contract is, and what it means that an object is released or deprecated.
- Describe when you would leave classic code alone, and what you would still improve while you are in it.
- Name constructs the ABAP Keyword Documentation classifies as obsolete, and one that people often call obsolete but that is not.
- Name the three kinds of extensibility, and explain what developer extensibility needs: language version, released APIs and released BAdIs.

## 🔗 Related Chapters

Every chapter in this guide carries a lifecycle note that points back here:

- [05-Control-Statements](../05-Control-Statements/README.md) — `CHECK` and its replacements
- [09-Modularization](../09-Modularization/README.md) — function modules, subroutines and macros
- [11-Classical-Reports](../11-Classical-Reports/README.md) — classical lists and generic table access
- [12-Selection-Screens](../12-Selection-Screens/README.md) — selection screens and dynpro
- [13-ALV](../13-ALV/README.md) — the three ALV generations
- [14-Function-Modules](../14-Function-Modules/README.md) — batch input and `CALL TRANSACTION`
- [15-BAPIs](../15-BAPIs/README.md) — the released write interfaces
- [16-BADIs](../16-BADIs/README.md) — classic and new BAdIs
- [17-Enhancements](../17-Enhancements/README.md) — exits, enhancement points and modifications
- [20-Best-Practices](../20-Best-Practices/README.md) — the review checklist that applies all of this
- [22-ABAP-Unit](../22-ABAP-Unit/README.md) — testing classic and modern code
- [24-Mail](../24-Mail/README.md) — BCS, the released mail API and the legacy send function modules
- [25-HTTP-REST](../25-HTTP-REST/README.md) — the classic and the released HTTP APIs and the classic REST library
- [26-Maintenance-Views](../26-Maintenance-Views/README.md) — table maintenance and the business configuration maintenance that replaces it
- [27-Lock-Objects](../27-Lock-Objects/README.md) — the generated lock modules and the released lock API
- [28-Adobe-Forms](../28-Adobe-Forms/README.md) — Adobe forms, the released forms API, Smart Forms and SAPscript
- [29-Transport-Quality-Gates](../29-Transport-Quality-Gates/README.md) — the cloud-readiness check in ATC, and transport in the SAP BTP ABAP environment
- [30-Tools-AI-Assistance](../30-Tools-AI-Assistance/README.md) — ADT as the environment of every language version
- [31-Business-Workflow](../31-Business-Workflow/README.md) — classic workflow, flexible workflow and what replaces them in ABAP Cloud
- [32-IDoc-ALE](../32-IDoc-ALE/README.md) — IDoc and ALE, and what replaces them in ABAP Cloud
- [33-ABAP-Dictionary](../33-ABAP-Dictionary/README.md) — Dictionary views, appends and extension in ABAP Cloud
- [34-Authorization-Checks](../34-Authorization-Checks/README.md) — authorization checks in both language versions
- [35-Number-Ranges-Change-Documents](../35-Number-Ranges-Change-Documents/README.md) — the classic number range and change document modules and their successors
- [docs/ABAP-Development-Rules.md](../docs/ABAP-Development-Rules.md) — the rules every classification cites
