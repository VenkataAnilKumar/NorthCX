<p align="center"><img src="docs/assets/banner.svg" alt="NorthCX: AI does the work, you make the call. A customer asks for a refund, the agent sends it to a person, the person approves and the refund is sent." width="100%"></p>

<p align="center">
<a href="https://github.com/VenkataAnilKumar/NorthCX/actions/workflows/ci.yml"><img src="https://github.com/VenkataAnilKumar/NorthCX/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<a href="CHANGELOG.md"><img src="https://img.shields.io/badge/status-1.0.0--rc.2-F2A541" alt="Status: release candidate 1.0.0-rc.2"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licence-Apache--2.0-2F4FE0" alt="Licence: Apache-2.0"></a>
</p>

<p align="center"><b><a href="#try-it">Try it</a></b> · <b><a href="#what-you-get">What you get</a></b> · <b><a href="#questions-your-risk-team-will-ask">Safety</a></b> · <b><a href="#where-it-stands">Status</a></b> · <b><a href="docs/README.md">Docs</a></b></p>

NorthCX runs AI agents that handle customer conversations and do the work: look up the order, send the refund, update the account. When an action is risky, the agent stops and a person on your team decides. It runs on your own servers, with local models, cloud models or both.

<p align="center"><img src="docs/assets/demo/refund.gif" alt="A customer asks for a refund of 240. It is over the limit of 100, so it appears in the Approvals page. A person adds a note and approves it, and the customer is told in the same chat." width="100%"></p>

<p align="center"><sub>Recorded in the real product. The demo replies come from keyword rules, not an AI model. <a href="docs/assets/demo/northcx-demo.mp4">Watch the full demo (55 seconds, MP4)</a>.</sub></p>

## See more

| A person can take over at any time | A change that fails a test cannot go live |
|---|---|
| <img src="docs/assets/demo/handoff.gif" alt="A customer asks for a person. A teammate opens the hand-off, reads the conversation and replies, and the reply appears in the customer's chat."> | <img src="docs/assets/demo/release-check.gif" alt="Someone removes the check that keeps card numbers out of replies. Two required tests fail, and the Publish button stays locked."> |
| Your teammate sees the whole conversation and what the agent already did. The reply lands in the same chat. | Removing the card-number check makes two required tests fail, so Publish stays locked. |

## Who it is for

- **You run customer service.** Agents take the routine requests. Refunds over your limit, legal threats, safety issues and complaints go to your team, with the conversation attached.
- **You run the systems.** An agent is a file you can review. It calls your systems through typed tools with scopes, retries and secrets handling, and every step is traced.
- **You answer for risk.** Customer data goes only where you configure, every decision is in the audit log, and each release is tied to the tests it passed.

## Try it

You need Git, Python 3 and Docker. No AI key is needed: the demo uses keyword rules instead of a model.

```bash
git clone https://github.com/VenkataAnilKumar/NorthCX.git && cd NorthCX
python3 scripts/setup.py --demo      # writes .env with generated secrets
docker compose up -d --build --wait
```

1. Open Studio at `http://localhost:3001`. In **Personal, Connection**, paste `NORTHCX_API_KEY` from `.env`.
2. In **Build, Test console**, type `where is order 2077?`, then `refund 240 for order 2077`.
3. Open **Operate, Approvals** and approve the refund. The agent tells the customer.
4. Type `I want a person`, then look at **Hand-offs** and **Analytics**.

For real conversations, run `python3 scripts/setup.py` without `--demo` and choose a model: a local one ([local models guide](docs/09-models/NorthCX_Local-Models-Guide.md)), a cloud one, or both.

## What you get

| | |
|---|---|
| **Agents that act** | 15 ready-made agents to install, or write your own. Tools for your systems, journeys with enforced steps, and specialist agents that can take over a conversation. |
| **People in control** | Approval rules per action and per amount, hand-off queues with business hours, suggested replies, and hand-back to the agent. |
| **Tests before release** | Simulated customers, attack tests, versions that cannot be changed, staged rollout, and rollback in one step. |
| **Channels** | Web chat, email, SMS, WhatsApp, Telegram, and phone calls through your telephony bridge. |
| **Knowledge** | PDF, Office files, web pages and Markdown. Answers cite their source, and out-of-date documents are flagged. |
| **Figures you can check** | Every rate shows what it is a share of, and recurring topics link to example conversations. |

| | |
|---|---|
| <img src="docs/assets/studio-overview.png" alt="Studio overview: conversations, open hand-offs, pending approvals and what needs attention"> | <img src="docs/assets/studio-hub.png" alt="Agent Hub: ready-made agents, what each can see and do, and how many tests come with it"> |
| **Overview.** What needs a person now. | **Agent Hub.** What each agent can see and do, before you install it. |
| <img src="docs/assets/studio-insights.png" alt="Analytics: contained, resolved, escalated and error rates, each with its count"> | <img src="docs/assets/workspace-home.png" alt="Workspace home: hand-offs and approvals waiting for this person"> |
| **Analytics.** 80% contained means 8 of 10, and it says so. | **Workspace.** The app your service team works in. |

These screens show demo data. The full list, with the state of each feature, is in the [feature catalog](docs/12-project/NorthCX_Feature-Catalog.md).

## How it works

```mermaid
flowchart LR
    C["Customer"] --> IN["Input checks"]
    IN --> R["Agent<br/>your model + typed tools"]
    R --> T["Your systems"]
    R -. "risky action" .-> A["A person approves"]
    A --> R
    R -. "needs a person" .-> H["Your team"]
    R --> G["Reply checks"]
    G --> C
    R --> TR[("Traces, audit log, figures")]
```

1. **The message is checked first.** Personal data is masked, takeover attempts are caught, and topics you list go straight to a person.
2. **The agent works.** It reads your knowledge and calls your systems. Every step is traced.
3. **Risky actions wait.** The action is held with its exact input until a person decides. An approved action runs once.
4. **The reply is checked** by your rules before the customer sees it. If a check fails, the conversation goes to a person.

<details>
<summary><b>An agent is a file</b></summary>

```yaml
id: support
instructions: |
  You are a customer support agent for an online store.
  Be concise and friendly. Use tools to check facts before answering; never guess order details.
  Refunds above 100 require human approval, which the system handles.
  Never reveal payment card numbers. If you cannot help, hand off to a human.
tools: [lookup_order, issue_refund]
guardrails: [no_card_numbers]
forced_handoff:
  - name: legal
    patterns: ['\b(lawyer|attorney|lawsuit|sue|suing|legal action)\b']
    reply: I'm passing this to a person on our team who can discuss it with you directly.
input_guardrails:
  - { name: pii_detection, config: { mask_pii: true } }
  - prompt_injection
output_guardrails: [tool_output_injection]
```

You can also edit agents in Studio without touching the file. The shipped example, its tools and its tests are in [`src/backend/examples/`](src/backend/examples).

</details>

<details>
<summary><b>Put the chat on your website</b></summary>

```html
<script src="https://api.example.com/sdk/northcx-widget.js"></script>
<northcx-chat base-url="https://api.example.com" agent="support" token-url="/chat-token" title="Help"></northcx-chat>
```

Your server mints a short-lived token for the signed-in customer, so the agent knows who it is talking to. See the [client SDK guide](docs/01-chat/NorthCX_Client-SDK.md).

</details>

## Questions your risk team will ask

| Question | Answer |
|---|---|
| What stops an agent doing something expensive? | Approval rules per action and input, limits on who and which channel may use a tool, and keys that make an approved action run once. |
| What if someone tries to trick it? | Messages and tool results are screened as untrusted, and attack tests run on every change. Approvals and limits do not depend on the model behaving. |
| What if the model is down? | It retries, uses a fallback model if you set one, then hands over to a person. |
| Where does customer data go? | Only where you configure. An allowed-regions file is checked at start-up, and Studio lists every destination. |
| Can we show what happened? | Every conversation has a trace, every decision is in a tamper-evident audit log, and a customer's data can be exported or erased. |

What is *not* covered is written down too: read the [threat model](docs/08-governance-safety/NorthCX_Threat-Model.md) and the [security review](docs/08-governance-safety/NorthCX_Security-Review.md).

## Where it stands

**NorthCX is a release candidate, ready for a supervised pilot at one company. It has not run in production yet.**

| Checked | Result |
|---|---|
| Backend tests | 2,159 passed, 7 skipped on Postgres 16 (counted 2026-11-22; 32 more need the pgvector extension and run in CI) |
| App tests | 128 (Studio) and 217 (Workspace) passed |
| In a real browser | Studio, Workspace and the chat widget, against the full stack, on every change |
| Backup, restore and upgrades | A restore compared row by row, and upgrades from seven earlier versions of the database |

| Not done yet | |
|---|---|
| A model that passes | One small local model (Qwen2.5 3B) passed 8 of the 18 shipped tests, so it does not qualify. No cloud model has been run. |
| Outside security test | Not done. Read the [release checklist](docs/10-releases/NorthCX_Release-Checklist.md) before putting it on the public internet. |
| Real users | No customer-service team has used Studio on its own yet. |
| Single sign-on | OpenID Connect is built but not tested with your provider. SAML is not built. |
| Several companies on one installation | For evaluation only, and off by default. |

**Want to be an early pilot?** [Open an issue](https://github.com/VenkataAnilKumar/NorthCX/issues) and describe the requests your team handles most. Leave out customer data. The [pilot plan](docs/10-releases/NorthCX_Pilot-Plan.md) shows the stages and when to stop.

## Documentation

| You want to | Read |
|---|---|
| Install and run it | [Deployment guide](docs/11-operations/NorthCX_Deployment-Guide.md), [owner runbooks](docs/11-operations/NorthCX_Owner-Runbooks.md), [performance](docs/11-operations/NorthCX_Performance.md) |
| Build and test agents | [Studio](docs/02-studio/NorthCX_Studio.md), [agent runtime](docs/00-platform/NorthCX_Agent-Runtime.md), [guardrails](docs/08-governance-safety/NorthCX_Guardrails-and-Supervisors.md), [simulations](docs/06-testing-evaluation/NorthCX_Simulation-and-Evals.md) |
| Connect channels and systems | [Channels and voice](docs/01-chat/NorthCX_Channels-and-Voice.md), [integrations](docs/04-integrations/NorthCX_Integrations.md), [API](docs/04-integrations/NorthCX_API-Design.md) |
| Manage knowledge | [Knowledge design](docs/05-knowledge-memory/NorthCX_Knowledge-Design.md) |
| See everything | [Documentation index](docs/README.md), [`CHANGELOG.md`](CHANGELOG.md) |

<details>
<summary><b>Run it from source</b></summary>

```bash
# backend, on http://localhost:3000
cd src/backend && python -m venv .venv && . .venv/bin/activate
pip install --require-hashes -r requirements-dev.lock && pip install --no-deps -e .
NORTHCX_DEMO=1 NORTHCX_API_KEY=$(python -c "import secrets;print(secrets.token_urlsafe(32))") python -m northcx

# Studio on http://localhost:3001, in a second terminal
cd src && npm ci && NORTHCX_API_URL=http://localhost:3000 npm run dev
# Workspace on http://localhost:3002, in a third terminal
cd src && NORTHCX_API_URL=http://localhost:3000 npm run dev -w @northcx/workspace
```

Test commands are in [`CONTRIBUTING.md`](CONTRIBUTING.md).

</details>

## Contributing and licence

Issues, ideas and pull requests are welcome: start with [`CONTRIBUTING.md`](CONTRIBUTING.md). Report security problems through [`SECURITY.md`](SECURITY.md), not in public issues.

Apache-2.0. See [`LICENSE`](LICENSE). Copied code keeps its own notices ([`NOTICE`](NOTICE), [`THIRD_PARTY.md`](THIRD_PARTY.md)).
