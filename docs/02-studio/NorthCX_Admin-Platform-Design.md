# NorthCX admin platform and staff workspace: design

Status: **Partly built**. Updated: 2026-12-23. Master for: screen-by-screen notes for the Admin app (names and tab lists: NorthCX_Platform-Features-and-Tabs.md). What is built is in the "Today" and "Status" columns of sections 2 and 4a, checked against the page code on 2026-12-23 (read, not run); the rest of the text is the design of 2026-11-09, and work package numbers (WP, E) refer to the plan of that time. The screens are static mockups with sample data (a company called "Acme Support" is invented for the pictures); they show intent, not working software. Sources: the current Studio, the implementation plan (E1, E3, E5, E7, E10), and the market research in `00-reference/NorthCX_Feature-Research-2026-11.md`.

> **Names in this document (updated 2026-11-09).** Older sections were written before the names were final. Read them with this map. **Workspace:** Threads is Inbox; Chat is Pilot; Knowledge is Library; Artifacts is Outputs; Projects is Spaces; Workflows and Scheduled are Automations; Reviews is Quality; Insights is Performance. **Admin:** Knowledge is Library; Insights is Analytics; Connectors (organization) is Systems; Settings is Organization settings; Connectors and MCP is Systems (organization) and Connectors plus MCP servers (Personal); Usage and cost and Billing and plan are one page, Usage and billing; Builder and Automations are added to Build. **Navigation:** both apps now show a few left items with sub-tabs (six each); see `NorthCX_Platform-Features-and-Tabs.md`, which takes precedence over this document for names, tab lists and the status of each feature (decisions 153 to 176). The mockup images were regenerated with the final names.


Source files: `02-studio/mockups/*.html` (regenerate with `python scripts/gen_design_mockups.py`, then `node scripts/shoot_mockups.js`). Images: `assets/design/`.

## 0. Layout decided on 2026-11-09 (supersedes the earlier arrangement where they differ)
The owner described the layout; the two windows are:

**Window 1, Workspace (the agent platform for staff).** Final names (decisions 153, 157, 162): six left items, Home, Pilot, Work (Inbox, Approvals, Customers), Assist (Assistants, Search, Library), Create (Outputs, Spaces, Automations) and Team (Quality, Performance), with a "New chat" button, recent chats and the signed-in person. The right side is the working space for the selected item. Some older mockups below were drawn before the names were final; their sidebars have been regenerated with the six items.

| Left item or tab | What it is | Mockup |
|---|---|---|
| Home | What needs you, what is ready, recent work, a prompt | ![Home](../assets/design/55-workspace-home.png) |
| Pilot | Give an assistant a task: clarifying questions, a plan to approve, live steps, a cited result | ![Pilot](../assets/design/50-pilot-research-plan.png) ![Chat](../assets/design/16-workspace-chat.png) |
| Work: Inbox | Customer conversations: needs me, agent is handling, resolved; reply and resolve with a note | ![Inbox](../assets/design/53-workspace-subtabs.png) ![Inbox, earlier drawing](../assets/design/20-workspace-threads.png) |
| Work: Customers | One customer across channels (second release) | ![Customers](../assets/design/58-workspace-customers.png) |
| Assist: Assistants | The assistants this person may use: search, favourites, what each can see and do, start a task | ![Assistants](../assets/design/54-workspace-subtabs-assist.png) ![Assistants catalog](../assets/design/37-workspace-agent-hub.png) |
| Assist: Search | One search across knowledge, conversations, hand-offs and outputs, with the access reason on each result | ![Search](../assets/design/17-workspace-search.png) |
| Create: Outputs | Everything assistants made and the person saved: versions, share, schedule, export | ![Outputs](../assets/design/56-workspace-create.png) |
| Create: Spaces | Instructions, sources, chats and outputs for one piece of work (team or private) | ![Spaces](../assets/design/18-workspace-projects.png) |
| Create: Automations | Work that runs by itself: triggers, steps, run history | ![Automations](../assets/design/19-workspace-scheduled.png) |
| Team: Quality, Performance | Review and coach; personal and team figures (leads and reviewers) | ![Quality](../assets/design/57-workspace-team.png) ![Performance](../assets/design/60-workspace-performance.png) |

**Window 2, Settings and admin (the admin platform).** A wide settings app opened from the profile menu. Since decision 168 its left side shows six items with sub-tabs (Overview, Operate, Build, Govern, Platform, Personal). Earlier description: **Personal** options (Profile, Preferences, Memory, Connectors, MCP servers, Notifications, Privacy and data, Usage and limits, API keys, Security and sessions) and an **Organization (administrators)** group (People and groups, Agents, Models and budgets, Policies, Access, Audit and activity, Connectors (organization), Data residency, Billing and plan). Everyone sees the Personal group; the Organization group appears only for roles that can use it. The organization pages are the admin screens drawn earlier (sections 3 and below).

| Option | What it holds | Mockup |
|---|---|---|
| Profile | Name, team, language, time zone, default assistant, reply style, signature; roles shown read-only | ![Profile](../assets/design/21-settings-profile.png) |
| Memory | What assistants remember: read, edit, erase, export; personal and team; on/off | ![Memory](../assets/design/22-settings-memory.png) |
| Connectors and MCP servers | Connect systems, see scopes, enable or disable individual tools; remote tools write-by-default and approval-gated; organization policy can lock third-party servers | ![Connectors and MCP](../assets/design/23-settings-connectors-mcp.png) |

What exists today for these (2026-12-23): Profile shows name, role and permissions only; Memory lists and deletes the notes kept about you (no edit, export, team memory or off switch); MCP servers are connected for the whole organization under Build, Connections, not per person; outputs, spaces and automations are built in the Workspace. The earlier three-column and session-style Workspace mockups (09, 15) remain as variants for the Inbox page.

Sections 0a to 0f (the design rounds of 2026-11-09 with their earlier names) are in `../99-archive/NorthCX_Admin-Design-History.md`.

## 0g. Workspace tab names and the Pilot window (owner-approved names, 2026-11-09)
**Final Workspace tab names** (replacing the earlier ones): Work: **Inbox** (was Threads), **Approvals**, **Customers**; Assist: **Pilot** (was Chat), **Assistants**, **Search**, **Library** (was Knowledge); Create: **Outputs** (was Artifacts), **Spaces** (was Projects), **Automations** (was Workflows and Scheduled, merged; Recurring is a filter); Team (leads and reviewers): **Quality** (was Reviews), **Performance** (was Insights); plus Home and Settings. Earlier sections of this document use the old names; the mockups were regenerated with the new ones.

**Assistants versus Pilot.** Assistants is the catalog of predefined staff assistants your organization made available (from the Agent Hub); Pilot is the conversation where you give one a task. "Agent" means the customer-facing AI; "assistant" means the staff-facing helper.

**The Pilot window.** Left: the Workspace navigation with recent chats. Centre: the conversation and a composer. Right: a panel with inner tabs **Plan, Result, Files, Sources, Context, Steps, Side chat**. The composer has a **+ menu** (space, files, Library sources, a conversation or customer as masked context, connected systems, skills and playbooks, pasted link or screenshot), a **task style** (Quick answer, Think, Research, Do) and a **model mode** (Auto, Faster, Best quality, Private only). Research and Do show a plan first, with clarifying questions, an estimate of time and cost, and "Approve and run" or "Run in background"; the Steps tab shows a live run with pause and stop (redirect in the second version), and the run can be replayed later; steps that write anything stop and ask first. Files are checked before the assistant sees them (a scan without text is refused with a reason; a PDF is read as text with personal data masked), and spaces carry their own instructions, files, sources and memory.

![Plan](../assets/design/50-pilot-research-plan.png)
![Add menu and Files](../assets/design/51-pilot-add-menu-files.png)
![Live run](../assets/design/52-pilot-live-run.png)

What exists today (2026-12-23): Quick answer, Think, Do (proposes actions the person confirms) and Research with a plan to edit and approve, pause and stop, and the tabs Plan, Steps, Result and Sources; a space can be chosen, with its instructions and files. Not built: the Files, Context and Side chat tabs, the + menu and the model mode. Decided (decision 163): Quick answer and Research first, Think and Do later; the plan shows for Research and Do only; pause and stop first, redirect second; file limits set per space by an administrator.

## 1. Who uses what

![Surfaces and navigation](../assets/design/11-information-architecture.png)

One sign-in and one design system. **Admin platform** (today's Studio, extended) is for administrators, release managers, developers, reviewers and auditors. The **staff workspace** is a separate app for support staff and team leads, because its audience, speed needs and permissions differ. Developer portal, ops console and back office come later and are only drawn here as boxes.

## 1a. Together or separate: what other platforms do
Per the project rule, other companies' products are named only in `00-reference/NorthCX_Feature-Research-2026-11.md` (sections 7 to 9, with sources). Evidence is thin (product pages and third-party write-ups, no interface captures), so this is a pattern, not a measurement.

The pattern across employee AI workspaces, customer-service agent platforms, enterprise chat products and coding-agent workbenches: **people who do the work and people who govern the system get different surfaces**, tied together by one identity and a shared look. One customer-service helpdesk keeps both in a single app because its staff are the same people who configure the agent; the rest separate them. Working surfaces share one layout: threads on the left with status, the conversation in the middle, the work product on the right, several threads open at once. Administration is separate, off by default for risky capabilities, switched on per scope, and inherited from a higher level that lower levels cannot override. Two ideas carry into the design: parallel threads with visible status in the workspace queue, and every admin setting showing where it comes from and whether it is locked from above.

**Recommendation for NorthCX:** separate windows (separate addresses and navigation) with one sign-in, one design system and deep links between them. The staff workspace is its own app because its audience works all day in one queue, needs speed and a narrow permission set, and should never show configuration. The admin platform (Studio, extended) holds operate, build, govern and platform items for the people who configure and oversee agents. Small cross-links keep them feeling like one product: "Open in workspace" from a hand-off, "Open in admin" from an agent. A person with both roles gets an app switcher in the top bar.

### How the two windows look together
![Two windows](../assets/design/14-two-windows.png)
Two browser windows at different addresses, one sign-in. The app switcher (shown open in the Admin window) appears only for people who hold roles for both. Links jump across: a hand-off row in Admin opens the conversation in Workspace; an agent name in Workspace opens that agent in Admin.

## 2. Navigation (admin platform)

Six left items with sub-tabs replace the 1.0 flat list of 14 items (decision 168): Overview, Operate, Build, Govern, Platform and Personal. Items a role cannot use are hidden, not greyed out. The organization pages:

| Group | Items | Today in Studio |
|---|---|---|
| **Overview** | (its own left item) | Built as a first version: conversations, resolution, open hand-offs, pending approvals, a needs-attention list, agents, hand-offs by trigger, tools used and satisfaction |
| **Operate** | Conversations, Hand-offs, Approvals, Review and QA, Monitoring, Analytics | All built |
| **Build** | Agents (catalog), Agent Hub, Builder, Library, Automations, Simulations, Models and budgets, Test console | All have a page (Automations opens the Workspace); Guided setup, Release requests and Connections were added |
| **Govern** | People and groups, Access keys, Policies, Audit and activity, Trust and reliability, Data residency | All built (keys and audit share one page) |
| **Platform** | Channels, Systems, Usage and billing, Organization settings | Channels, Usage and billing and Organization settings are built, and System health was added; there is no Systems page (MCP servers are under Build, Connections) |

Top bar on every page: global search (Ctrl K), tenant switcher (appears once multi-tenancy exists; hidden for single-company installs), environment switcher, alerts, account menu.

## 3. Screens

### Overview: what needs attention
![Overview](../assets/design/01-admin-overview.png)
Answers "what do I do first": alerts, approvals waiting, budget warnings, expiring keys, sync problems, each with one button. Health per agent, channel mix, spend by team, recent changes. Uses existing insights, alerts, approvals and audit data; spend by team needs E1.6 and WP3.6.

### Agent catalog and governance
![Agent catalog](../assets/design/02-agent-catalog.png)
![Agent governance](../assets/design/03-agent-governance.png)
The catalog adds owner, purpose, team, model, release state, tool count (and how many write), cost and health. The governance tab shows what the agent may do (each tool's effect, scope and approval rule), its guardrails, limits and budget, who can change or release it, and the release gate. Tools, guardrails and gates exist in the backend; owner, purpose and team are not in the agent definition, and the governance tab is not built; per-agent budget and group access depend on WP1.6 and WP3.2.

### People and groups
![People and groups](../assets/design/04-people-groups.png)
Provisioned from the identity provider (SCIM); roles come from group bindings, effective permissions are the union. Deactivation ends sessions and revokes keys in one step. Built: groups, roles from groups and SCIM (WP3.2, WP3.3).

### Access keys (scoped)
![Access keys](../assets/design/05-access-keys.png)
Keys limited to named agents and environments, with expiry and last-used. A drawer holds the create form so the list stays in view. Built in the API (WP3.1); the page creates keys with a role and expiry but cannot limit them to agents or environments.

### Models and budgets
![Models and budgets](../assets/design/06-models-budgets.png)
Providers with capabilities and operator-set prices, budgets per team and per conversation in currency, fallback order, and a refusal for a model that cannot call tools. Built: providers, prices, fallback order and daily budgets for the organization. Budgets per team or per conversation in currency are not built (an agent can have a token limit per turn).

### Audit and activity
![Audit and activity](../assets/design/07-audit-activity.png)
Staff actions and agent actions in one searchable record, with the approval reference on agent actions and the integrity status of the hash chain. Built: the audit log with filters by action and person and an integrity check, including approval decisions and the tools a routine calls. The tool calls an agent makes in a conversation are in its trace, not in this log.

### Systems (organization; was "Connectors and MCP")
![Systems](../assets/design/08-connectors-mcp.png)
Every external system an agent can use, with allowed hosts, tools (and which write), who uses it, health, a test button and the events-webhook test (built in WP0.8). MCP servers are built under Build, Connections (hosts, tools, review and approve, check). YAML connectors are still files, and no screen covers both or has the events-webhook test (it exists in the API).

### Review and QA
![Review and QA](../assets/design/10-review-qa.png)
A queue built from hand-offs, low ratings, guardrail blocks, outliers and random samples, scorecards, reviewer calibration and sampling rules; a failed review can become a regression scenario. Built: the review queue here; scorecards, calibration and sampling in the Workspace (Quality). Assignment is not built.

### Policies (where each setting comes from)
![Policies](../assets/design/13-policies.png)
Each setting shows its value, which level set it (platform, tenant, team, agent), whether it is locked from above and what it applies to. A lower level may be stricter, never looser. Built differently: organization policies (guardrails for every customer agent) with proof cases, a second person's approval and a lock. Most other settings are still environment variables, without a view of where each comes from.

### Staff workspace, session-style variant
![Session-style workspace](../assets/design/15-workspace-session-style.png)
An alternative arrangement of the same window, taking the session-list idea from coding-agent workbenches: a thread list grouped by who needs to act (needs me, agent is handling, resolved today) with status and team filters; a title bar with buttons that open Conversation, Customer, Knowledge, Trace and a side chat; a details column (where it is, what the agent did, what is running, context use); and under the reply box a row with queue, **reply mode** (draft only, review before send, send), copilot and budget. Reply mode is the staff counterpart of the approval modes agents already have. This is a layout idea, not a copy of any product.

### Staff workspace
![Staff workspace](../assets/design/09-staff-workspace.png)
Three columns: queue, open conversations as tabs with their status, conversation with inline approval and an editable draft reply, and a side panel with a summary, knowledge suggestions and the customer's context. Built as a simpler Inbox (list and detail); see the Status column in section 4a.

## 4. Components
![Components](../assets/design/12-components.png)
Buttons (primary, secondary, destructive), status badges, stat tiles, budget bars, tables with row actions, tabs and filters, form fields, drawers, empty, loading and error states, confirm dialogs, trace timeline. They use the shared design tokens (light and dark). What `packages/ui` has today is in section 4a.

## 4a. Components of the two windows (decided: two separate apps)
Decision of 2026-11-09: the staff **Workspace** and the **Admin** platform are two separate apps with one sign-in and one design system. The Status columns were checked against the code on 2026-12-23. The Workspace left rail follows the six left items (Home, Pilot, Work, Assist, Create, Team); the queue list below is the Inbox.

### Window 1: Workspace (`apps/workspace`, for support staff and team leads)
| Area | Components | Status |
|---|---|---|
| Frame | App header with search, status (available, away), notifications, account menu, app switcher | App switcher, page search and the signed-in name exist; staff status, notifications and an account menu do not |
| Left rail | Queue list (by team, with waiting time and priority), open-thread tabs with status (approval, replying, resolved), saved searches, drafts, team playbooks | The Inbox lists hand-offs as open or resolved; team queues, waiting time, priority, open-thread tabs and saved searches are not built |
| Conversation | Message timeline (customer, agent, staff, system notes), hand-off banner with reason, inline approval card (approve, reject, ask for more), reply composer with draft reply, regenerate, attach, canned answers | Transcript, reason, approvals in the conversation, a suggested reply and saved replies exist; a person cannot send a reply or attach a file from the Inbox |
| Right panel | Conversation summary, suggested knowledge sources with the passage used, customer context (plan, orders, identity verified), conversation tags, related past conversations | Summary and the facts the agent knew exist (shown in the main column); the rest is not built |
| Actions | Resolve, return to agent, transfer to queue or person, add note, set tag, flag for review | Resolve, return to agent and a note are built; transfer, tag and flag are not on this screen |
| Search | One search across knowledge, conversations and hand-offs, with access applied per result | Built (knowledge, conversations, hand-offs) |
| Ask the copilot | Side chat with a staff agent (search, summarise, draft, report) | The Pilot is its own page; there is no side chat in the Inbox |
| States | Empty queue, loading, error, offline banner, session expired | Empty, loading and error exist in `packages/ui`; an offline banner and a session-expired state do not |

### Window 2: Admin (`apps/studio`, extended, for administrators, release managers, developers, reviewers, auditors)
| Group | Pages and their components | Status |
|---|---|---|
| Frame | Six left items with sub-tabs (decision 168), global search (Ctrl K), tenant and environment switchers, alerts bell, account menu, app switcher, role-aware hiding | Left items with sub-tabs, page search (Ctrl K, pages only), app switcher and role-aware hiding are built; tenant and environment switchers, an alerts bell and an account menu are not |
| Overview and Operate | **Overview** (its own left item: needs-attention list, stat tiles, agent health, channel mix, spend by team, recent changes); **Conversations** (search, filters, transcript, trace timeline); **Hand-offs** (queue, detail, resolve); **Approvals** (list, decision, expiry); **Review and QA** (queue, scorecard form, calibration, sampling rules, create scenario from review); **Monitoring** (alerts, findings, delivery status); **Analytics** (figures with denominators, plain-language questions) | Built, except: Overview has no agent health, channel mix, spend by team or recent changes; scorecards, calibration and sampling are in the Workspace (Quality), not here |
| Build | **Agents** (catalog table, spec editor, versions and releases, rollout panel, governance tab); **Agent Hub** (browse, install wizard, updates, my organization); **Builder** (drafts, refine, improvement loop); **Library** (sources, documents, import, crawl and schedules, search test, indexing status); **Automations** (all workflows, publish review, kill switch); **Simulations** (scenarios, runs, scenario editor, gate status); **Models and budgets** (providers, prices, capabilities, budgets, fallback order, routing); **Test console** | Built, except: the catalog has no owner, purpose, team, cost or health and there is no governance tab; providers, prices and routing are shown but set in files; Automations is in the Workspace |
| Govern | **People and groups** (people, groups, role bindings, provisioning status); **Access keys** (list, scoped-key drawer, expiry, last used, revoke); **Policies** (setting table with source, lock and applies-to, change history); **Audit and activity** (filters, staff and agent actions, approval reference, integrity status, export); **Trust and reliability** (guardrail blocks, supervisor interventions, adversarial-suite trend, what has not been done); **Data residency** (destination report, policy) | Built, except: provisioning status is not shown; a key can be limited to agents and environments through the API but not on the page; Policies has versions but no source or applies-to for other settings; Audit has no export; Trust shows live controls, not blocks, interventions or trends |
| Platform | **Systems** (outside systems, allowed hosts, tools, outbound events and the test sender, health); **Usage and billing** (spend by agent, team, model and period with export; plan and invoices); **Organization settings** (single sign-on, SCIM, session policy, alerts, retention, branding) | Usage by agent, team, model and period is built without export, plan or invoices; Organization settings shows limits, provider and switches, read-only; single sign-on and SCIM work but are set in the environment; Systems, session policy and branding are not built |

### Shared by both windows (`packages/ui` and `packages/api-client`)
| Kind | Components | Status |
|---|---|---|
| Layout | App frame, page header with actions, tabs, two-column and three-column layouts, drawer, modal, confirm dialog | App frame, page header, tabs, sub-tabs and card built; drawer, modal and confirm dialog are not (the pages use the browser's own confirm) |
| Data | Data table (sort, filter, row actions, bulk select, pagination), stat tile, budget bar, ratio display, timeline, trace timeline, answer charts | Stat tile, bar list, line chart, conversation list and trace timeline built; a shared data table and budget bar are not |
| Inputs | Text, select, multi-select chips, date range, toggle, key-value editor, search box with filters | Toggle and segmented control built; the rest are plain styled fields |
| Feedback | Status badge, toast, inline error, empty state, loading skeleton, error box with retry | Status badge, error box with retry, empty and loading states built; toast and skeleton are not |
| Policy | Setting row with source and lock, inherited-value indicator | Not built |
| Identity | Sign-in (SSO), session expiry, role gate, tenant switcher, app switcher | Sign-in, role gate (`useMe`) and app switcher built; tenant switcher and session-expiry notice are not |
| Foundations | Design tokens (light and dark), focus ring, spacing and type scale, icons | Built (light and dark, accent, density, text size, high contrast, reduced motion, icons) |

## 5. Rules for every screen
Hide what the role cannot do; confirm before anything destructive and record it in the audit log; show an empty, loading and error state; keyboard and screen-reader support (labelled controls, visible focus, no colour-only status); no layout depends on hover; works at tablet width; every number says what it counts and over what period (the provisional resolution rate says so on the tile).

## 6. Build order (the plan of 2026-11-09)
Since then every slice except B has been built in part or in full; B (the catalog's owner, purpose and team fields and the governance view) has not. What is missing from each is in the Status columns of section 4a. Vertical slices, each ending with backend, screens, tests and refreshed screenshots, in this order:

| Slice | Contents | Depends on |
|---|---|---|
| A | New shell (six left items with sub-tabs, top bar, global search, environment switcher), component library in `packages/ui`, Overview v2 | nothing new (early shell code exists) |
| B | Agent catalog and governance view, owner/purpose/team fields | small spec change |
| C | Scoped keys (WP3.1) and the audit and activity view with agent actions | WP3.1 |
| D | People, groups and role bindings (WP3.2), then SCIM (WP3.3) | WP3.1 |
| E | Models and budgets screens | E1 (WP1.3 to 1.6) |
| F | Systems and MCP screens | E4 |
| G | Review and QA: scorecards, calibration, sampling | E7 |
| H | Staff workspace app (`apps/workspace`) | E5 and tenancy decisions |

## 7. Decisions (status 2026-11-09)
All decisions from this document are made. Open versus commercial (D1) is deferred on purpose (decision 176). See the decision log (153 to 176) and `NorthCX_Platform-Features-and-Tabs.md`.
1. **One app or two:** two separate apps, Workspace and Admin (decided; section 4a).
2. **Naming of the staff product (D2):** working name NorthCX Workspace (decision 170).
3. **Tabs and navigation:** six left items with sub-tabs in each app (decisions 157, 168); the first Workspace release is Inbox, Approvals, Pilot, Assistants, Search and Library (decision 162).
4. **Build order:** slice A first; the order follows the implementation plan (E1, E2, E3, E5, E6, E22, E8).
5. **Figma:** the mockups are HTML and PNG; a Figma file has not been made.
6. **Deferred on purpose:** D1, open versus commercial (blocks pricing; decision 176).
