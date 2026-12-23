import { Suspense } from "react";
import { act, cleanup, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import AgentVersions from "../app/agents/[id]/page";
import EditAgent from "../app/agents/[id]/edit/page";

vi.mock("next/navigation", () => ({ useSearchParams: () => new URLSearchParams(""), useRouter: () => ({ push: vi.fn() }) }));

const version = { id: "v1", agentId: "order-status", number: 1, digest: "d1", author: "ann", createdAt: 1700000000, note: null, live: false, everReleased: false };
const spec = { id: "order-status", instructions: "Answer order questions.", tools: ["lookup_order"] };
const json = (status: number, body: unknown) => new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json" } });
let versions: unknown[] = [];

beforeEach(() => {
  vi.stubGlobal("fetch", vi.fn(async (url: string) => {
    const path = String(url).replace(/^.*\/v1/, "/v1").split("?")[0];
    if (path === "/v1/agents/order-status/live") return json(404, { error: { code: "not_found", message: "Unknown agent 'order-status'" } });
    if (path === "/v1/agents/order-status/versions") return json(200, { versions });
    if (path === "/v1/agents/order-status/versions/1") return json(200, { ...version, spec, specYaml: "id: order-status\n" });
    if (path === "/v1/agents/order-status/releases") return json(200, { releases: [] });
    if (path === "/v1/agents/order-status/environments") return json(200, { agentId: "order-status", strictPromotion: false, environments: Object.fromEntries(["dev", "staging", "production"].map((e) => [e, { version: null, release: null, servedFrom: "production", servedVersion: null }])) });
    if (path === "/v1/agents") return json(200, { agents: [] });
    if (path === "/v1/me") return json(200, { name: "ann", role: "admin", permissions: ["*"], openMode: false });
    return json(404, { error: { code: "not_found", message: "not in this test" } });
  }));
});
afterEach(() => { cleanup(); vi.unstubAllGlobals(); });
const open = async (page: React.ReactNode) => { await act(async () => { render(<Suspense>{page}</Suspense>); }); };

describe("an agent that has a draft and nothing live", () => {
  it("opens, says that nothing is live, and starts the form from the draft", async () => {
    versions = [version];
    await open(<AgentVersions params={Promise.resolve({ id: "order-status" })} />);
    expect(await screen.findByText("Nothing is live yet. Publish a version to start.")).toBeTruthy();
    expect(screen.getByText("Version 1")).toBeTruthy();
    expect((screen.getByLabelText("Agent spec") as HTMLTextAreaElement).value).toBe("id: order-status\n");
    expect(screen.queryByText(/Unknown agent/)).toBeNull();
    expect(screen.queryByText("Spec file")).toBeNull();
  });

  it("still says so when the agent does not exist", async () => {
    versions = [];
    await open(<AgentVersions params={Promise.resolve({ id: "order-status" })} />);
    expect(await screen.findByText(/Unknown agent 'order-status'/)).toBeTruthy();
  });

  it("does not report an unknown agent in the editor", async () => {
    versions = [version];
    await open(<EditAgent params={Promise.resolve({ id: "order-status" })} />);
    await screen.findByText(/not in this test/);   // the catalogue is not part of this test: the page got past the agent
    expect(screen.queryByText(/Unknown agent/)).toBeNull();
  });
});
