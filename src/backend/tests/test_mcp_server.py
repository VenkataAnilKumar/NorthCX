"""`POST /v1/mcp`: the staff read tools for an outside assistant. The client is NorthCX's own MCP client, so a real client and the real endpoint meet."""
import httpx2
import pytest

from examples.support_agent import registry as example_registry
from northcx.access import AccessControl
from northcx.knowledge import InMemoryKnowledge, Source
from northcx.llm import ScriptedLLM, text
from northcx.mcp_client import McpClient, McpError
from northcx.memory import InMemoryMemories
from northcx.runtime import Runtime
from northcx.secrets import SecretStore
from northcx.server import create_app
from northcx.spec import AgentSpec
from northcx.store import InMemoryStore
from northcx.trace import TraceStore
from northcx.workspace_policy import StaffPolicy

BOOT = "boot" * 10
READ_TOOLS = {"search_conversations", "get_conversation", "list_handoffs", "list_approvals", "insights_overview", "summarise_conversation", "draft_reply", "search_knowledge"}


async def world(policy=None):
    rt = Runtime(ScriptedLLM([text("Sure.")]), InMemoryStore(), TraceStore(), memories=InMemoryMemories(), secrets=SecretStore({"crm": "crm-secret-0123456789"}))
    rt.workspace_policy = policy
    kb = InMemoryKnowledge()
    await kb.create_source(Source("faq", "FAQ"))
    await kb.upsert("faq", "w", "Warranty", None, "Every product has a two year warranty. crm-secret-0123456789", None)
    agent = example_registry().build(AgentSpec.model_validate({"spec_version": 1, "id": "support", "instructions": "help", "tools": []}), None)
    await rt.run(agent, "c1", "My email is jo@example.com and I want a refund.", customer_id="cust-1")
    ac = AccessControl(bootstrap_key=BOOT)
    app = create_app(rt, rt.traces, {}, access=ac, knowledge=kb)

    async def client(role, mode="auto", **scope):
        _, key = await ac.issue(role, role, "t", **scope)
        c = McpClient("northcx", "http://localhost/v1/mcp", {"localhost"}, secret="key", transport=httpx2.ASGITransport(app=app), mode=mode)
        return c, SecretStore({"key": key})
    return rt, app, client


@pytest.mark.parametrize("mode", ["auto", "legacy"])
async def test_a_staff_key_lists_and_calls_the_read_tools_masked_and_audited(mode):
    _, app, client = await world()
    c, key = await client("viewer", mode)
    tools = await c.list_tools(key)
    assert {t.name for t in tools} == READ_TOOLS and all(t.read_only_hint for t in tools)
    assert next(t for t in tools if t.name == "get_conversation").input_schema["required"] == ["session_id"]
    got = (await c.call_tool("get_conversation", {"session_id": "c1"}, key))["text"]
    assert "refund" in got and "jo@example.com" not in got
    async with httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app), base_url="http://localhost") as http:
        entries = (await http.get("/v1/audit?limit=20", headers={"authorization": f"Bearer {BOOT}"})).json()["entries"]
    assert any(e["action"] == "workspace.tool" and e["target"] == "get_conversation c1" and e["actor"] == "viewer" for e in entries)


async def test_a_configured_secret_never_leaves_in_a_result():
    _, _, client = await world()
    c, key = await client("viewer")
    got = (await c.call_tool("search_knowledge", {"query": "warranty"}, key))["text"]
    assert "two year warranty" in got and "crm-secret-0123456789" not in got


async def test_the_staff_policy_removes_a_tool_from_the_list_and_from_use():
    _, _, client = await world(StaffPolicy(roles={"viewer": sorted(READ_TOOLS - {"get_conversation"})}))
    c, key = await client("viewer")
    assert {t.name for t in await c.list_tools(key)} == READ_TOOLS - {"get_conversation"}
    with pytest.raises(McpError, match="no tool 'get_conversation'"):
        await c.call_tool("get_conversation", {"session_id": "c1"}, key)


@pytest.mark.parametrize(("name", "arguments"), [("remember_preference", {"note": "short answers"}), ("recall_preferences", {"query": "tone"})])
async def test_write_tools_and_the_pilots_own_notes_are_not_offered(name, arguments):
    _, _, client = await world()
    c, key = await client("admin")
    assert {t.name for t in await c.list_tools(key)} == READ_TOOLS
    with pytest.raises(McpError, match=f"no tool '{name}'"):
        await c.call_tool(name, arguments, key)


async def test_bad_arguments_and_a_failing_tool_are_explained_without_customer_text(monkeypatch):
    rt, _, client = await world()
    c, key = await client("viewer")
    with pytest.raises(McpError, match="session_id: Field required"):
        await c.call_tool("get_conversation", {}, key)

    async def broken(*_):
        raise RuntimeError("jo@example.com")
    monkeypatch.setattr(rt.store, "load_messages", broken)
    with pytest.raises(McpError, match="'get_conversation' failed in NorthCX") as e:
        await c.call_tool("get_conversation", {"session_id": "c1"}, key)
    assert "jo@example.com" not in str(e.value)


async def test_only_an_unrestricted_staff_key_is_served():
    _, app, client = await world()
    async with httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app), base_url="http://localhost") as http:
        assert (await http.post("/v1/mcp", json={})).status_code == 401
        for role, scope in (("channel", {}), ("viewer", {"agents": ["support"]})):
            _, key = await client(role, **scope)
            assert (await http.post("/v1/mcp", json={}, headers={"authorization": f"Bearer {key.get('key')}"})).status_code == 403
