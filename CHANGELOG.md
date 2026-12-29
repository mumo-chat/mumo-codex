# Changelog

## 1.1.0 — 2026-12-29

- Your agent can now send public web pages to a mumo panel. Give it a link, and the models read the page's text.
- Your agent can now send images to a mumo panel, so you can ask for feedback on a design or a screenshot.
- 3-model panels no longer require selecting the models (Premium-only).
- Answers that failed usually aren't charged, and the instructions now say so.

## 1.0.1 — 2026-12-26

Clearer instructions for reading the models' reactions and writing prompts.

- The guide to reactions matches what the tools now print: one list, starting with claims that changed a model's view. A changed view can be a narrower claim, not only a reversal.
- When you're diagnosing a problem, the agent is asked to keep what it observed separate from its own theory, so the models judge the evidence.
- In follow-ups, the agent names which models agreed, and on what.
- If a model's safety system declines a request, the agent tells you and does not retry it, rephrase it or send it to another model.
- The skill now says that what the agent sends goes to mumo and to the outside providers that serve the models.
- Recovering a lost session is shorter in the skill, with the steps in `references/operating-notes.md`.
- When you ask for mumo, a panel, or another lab's model, the agent runs it. Otherwise it offers once, in one line.

## 1.0.0 — 2026-12-22

Reasoning levels, and clearer instructions for follow-ups and multi-model questions.

- Each model's default reasoning level is now shown in `list_models`, and mumo Premium users can ask for more or less reasoning, for each model. A choice stays in effect for later rounds until you change it.
- Instructions clarified to reinforce existing behavior:
  - When you want the same model or panel to look again at the same work, the agent is more likely to continue the existing session than start a new one.
  - When you want two or three models to answer the same question, the agent is more likely to create one deliberation than to send separate single-model requests.
  - The agent is more likely to skip mumo for repetitive per-edit or per-item checks.

## 0.10.3 — 2026-12-18

Send the work itself, and keep revisions in one session.

- New skill section, "Send the material being reviewed": the agent puts the question in `prompt` and the actual diff, code, output or document in `reference`, not its own summary of it.
- A follow-up round can carry new or changed material in `reference`, so a review of a revision stays in the same session with the same models. This needs mumo MCP server 1.7.0; until the tool offers the field, the agent pastes the material into `prompt`.
- The agent runs a follow-up round without asking only when you have approved that for mumo. Otherwise it offers one and waits, as before.
- The skill sets `application` to "ChatGPT", or "Codex" when it is running in Codex, so a session started from ChatGPT is labelled ChatGPT and uses its default panel.
- The agent passes the same `application` to `list_models` as to a new round, so the defaults it shows are the ones the round will use.
- The agent leaves `web_search` unset unless you ask for no web search.
- The listing's commerce note no longer says that limit messages link to the plans page; they do not.
- New release notes.

## 0.10.2 — 2026-12-10

Listing text only. The skill, the tools and the server address are unchanged.

- New subtitle: "Ask a panel of AI models".
- New plugin description and a new opening paragraph for the listing description. Both now say what a panel does: multiple AI models respond to your prompt, then challenge and build on each other's answers.

## 0.10.1 — 2026-12-08

Clearer guidance on when a panel helps, sign-in steps for the app, and a refreshed listing.

- The skill's description now also names the moments people describe in their own words: going in circles, wanting fresh eyes, or asking what they are missing or what to cut.
- "When to use" says a panel fits when a decision would benefit from multiple perspectives, and adds a design that keeps growing and needs someone to say what to cut.
- Setup now gives the sign-in steps for the ChatGPT and Codex apps (Plugins, mumo, MCP servers, Connect) as well as the Codex CLI, and says what to do when mumo is not available in the user's region.
- New plugin description, a tightened listing description, and three new starter prompts: a renting-vs-buying debate between Claude and Gemini, picking a recent topic for a second perspective, and help with a decision you are on the fence about. The skill's starter is now the third of these.
- New screenshots show a round in the panel that opens beside the chat: the overview, the models' reactions, and one model's full answer.

## 0.10.0 — 2026-12-02

The agent reads each round itself.

- The skill no longer tells the agent to hand the wait for a round to a subagent. The agent you are working with calls `wait_for_round` and reads the round: the models' reactions first, then the answers where they matter.
- The skill now covers asking a single model as well as running a panel. Its description and "When to use" section say when each fits.
- The skill no longer says a round's web link opens on its reactions. The link opens a panel round on its Takeaway card.

## 0.9.2 — 2026-11-25

Listing details for the ChatGPT and Codex plugin directory. The skill, the tools and the server address are unchanged.

- New subtitle: "Claude, Gemini & more weigh in".
- New long description. It covers what a panel is for, how long a round takes, sharing, which providers receive prompts, how connected-app sessions are used, and where mumo is available.
- Three new starter prompts: a renting-vs-buying debate between Claude and Gemini, a stress test of your plan, and help choosing between options. The skill's starter now checks an answer you don't trust.
- Added a support link (mumo.chat/support) and the keywords second-opinion, decision-making and red-team.
- Added the review and publication details the directory asks for: test cases, no in-app purchases, and availability in the United States and Canada.

## 0.9.1 — 2026-11-24

Skill notes for mumo MCP server 1.6.0.

- A failed model's line now shows its error code and a short sentence saying what happened, and a response that did not finish normally shows a short state. The skill's notes describe the new lines.
- A compact re-read shows the model and how it ended, without token counts.
- A result that begins `Error: internal_error` means mumo itself failed. The skill tells the agent to say so and not to change the arguments.
- A round's web link appears once, in the header.

## 0.9.0 — 2026-11-21

Coordinated client release rendered from the mumo-mcp 0.9.0 baseline. It goes with mumo MCP server 1.4.0.

- `wait_for_round` results are text only. The second line is `Action: <value>`, with the same five values as before, and the skill now tells the agent to branch on that line. The third line names the session and round. Under the header, each model that failed, was cut off, hit a cap or was cut short by its provider gets an `Issue:` line.
- New section, "Hand the wait to a subagent". Where the client supports subagents, the agent creates the round itself and has a subagent on the same model wait and read. The subagent hands back the round without the full answers, the points no model reacted to, and a short note on tone. It hands back only a finished round, and says so when it could not read the whole result.
- Refusals start with `Error: <code>`.
- `references/operating-notes.md` and `references/synthesis.md` updated to match.

## 0.8.1 — 2026-11-21

- The plugin now connects with a browser sign-in. It no longer reads `MUMO_API_KEY`. After installing or updating, run `codex mcp login mumo` and allow access in the browser.
- The bundled MCP server address is now `https://mumo.chat/api/mcp/oauth`. The tools, billing and limits are the same.
- If you are updating from an earlier version, sign in once. The environment variable is no longer used by the plugin; the key stays valid on your account until you revoke it.
- To keep using an API key (CI, unattended agents), register the key server directly with `codex mcp add`; the README has the command.
- `SKILL.md` setup text, the skill's `agents/openai.yaml` server address and the README updated to match.

## 0.8.0 — 2026-11-20

Coordinated client release rendered from the mumo-mcp 0.8.0 baseline.

- The skill says "reactions" where it said "claim map", and calls the moderator's quote-plus-type items "your reactions". The `append_round` parameter is still `snippets`, and the `claim_map` field keeps its name.
- Reading the reactions: the read tools print reacted-to claims in four groups. Contested (a model challenged it), Open (a model wants it explored), Pivotal (a model called it central, or it changed a model's frame) and Kept (a model kept it). Agreement between models is not verification.
- The loop: summarize each round for the user and agree before running another. `append_round` needs a `prompt`. Wait with both the `session_id` and the `round_id`, and reuse the returned `round_id` after a timeout. An identical `append_round` call within 24 hours returns the first acknowledgement, so reword the prompt to retry a failed round.
- A family name (`"claude"`, `"gpt"`, `"gemini"`) works as a model. `list_models` is sorted by what your plan can run.
- Request a Takeaway only when the user asks for one.
- `detail: "compact"` on `wait_for_round` and `get_session` shortens long sessions.
- Reference files renamed: `references/claim-maps.md` is now `references/reading-reactions.md`, and `references/snippets.md` is now `references/writing-reactions.md`. The Confidence scores section is removed, because the tools do not print those fields.
- README updated to match.

## 0.7.0 — 2026-11-19

Coordinated client release rendered from the mumo-mcp 0.7.0 baseline.

- New tool: `ask_a_model` puts a question to one model of your choice and returns one answer, with no cross-model reactions or claim map. It is added to `enabled_tools` in `.mcp.json`; without that entry Codex cannot call it, so re-install or update the plugin to get it.
- `SKILL.md` has a new section on when to use `ask_a_model` and when to use `create_deliberation` instead.
- `SKILL.md` now tells the agent to surface each round's `web_url`. `claim_map_url` still works and carries the same value.
- README tool list updated.

## 0.6.1 — 2026-09-09

Listing polish only; no change to the skill or the MCP server config.

- `interface.screenshots` now carries two real images (a claim map with typed cross-model reactions, and a round of responses) instead of an empty array.
- `homepage` points at the Codex install walkthrough, `https://mumo.chat/install/codex`, rather than the site root.

## 0.6.0 — 2026-09-08

Coordinated client release rendered from the mumo-mcp 0.6.0 baseline.

- `.mcp.json` `enabled_tools` gains `share_session` — the tool was registered on the server but filtered out by the allowlist until now.
- `SKILL.md`: `share_session` in the tools table; `wait_for_round` one-id form; intro names the current model families and the typed cross-model reactions.
- `references/operating-notes.md` re-synced with the baseline.
- README tool list and intro updated.

## 0.5.0 — 2026-07-04

Reaction-visibility model + per-round Takeaway.

- New "Reactions are in the ledger, responses are on the record" section: participants never see each other's reactions — each model weaves its own prior reactions into its next response, and the claim map is the moderator's privileged preview. Moderator snippets are the one path that puts ledger content directly in front of the panel.
- Pacing note in "When to continue": positions develop across rounds — a reaction gets woven into the next round's prose, which draws reactions of its own a round later.
- Takeaway: `takeaway: true` (create + append) generates `round_takeaway` (`bottom_line` + `items[]`), the per-round summary. New `references/takeaway.md` (replaces `references/recap.md`).

## 0.4.0 — 2026-06-19

Skill triggering + prompt-voice updates.

- Triggering: dropped the "contested" gate — the description now leads with pre-implementation review (esp. anything touching auth, security, tokens, payments, data exposure, or migrations), not "contested decisions only."
- Author-bias counter (When to use): if you authored the plan or code under review, that's a reason FOR a panel — the author is the worst-positioned reviewer of their own work.
- New "Prompt voice" section: write the prompt first-person as the operator, not "You are X" case-study framing.
- Surface `claim_map_url` after each round so the user can open the claim map directly.

## 0.3.5 — 2026-05-22

README update.

## 0.3.4 — 2026-05-05

GUI-first install flow + skill subtitle alignment.

- **README install step 4** rewritten to lead with the Codex desktop app flow (side nav → Plugins → publisher dropdown → select mumo → "+" on the plugin card → "Install mumo"). The CLI `/plugins` flow is now an alternative for headless / terminal-only workflows. Most users live in the GUI; the install card is cleaner there.
- **`agents/openai.yaml` `short_description`** updated to "Multi-model deliberation panel. Diverse AI voices on contested decisions." Aligns the Skill subtitle in the install card's "Includes" section with the top-level plugin subtitle.

## 0.3.3 — 2026-05-05

End-to-end install confirmed: marketplace discovery, plugin install via in-session `/plugins`, skill loading, MCP server registration, and `list_models` round-trip all working. This release locks in copy + branding for the install card and rewrites the README install flow to reflect what actually works.

- **Logo** added at `plugins/mumo/assets/logo.png`. `interface.logo` and `interface.composerIcon` in `plugin.json` now point at it; previously the install card showed Codex's generic placeholder.
- **Copy revised for IDE-native audience.** Short description: "Multi-model deliberation panel. Diverse AI voices on contested decisions." Long description leads with "When Codex is about to make an architecture choice..." Default prompt is "Have mumo pressure-test this design before I commit." (sharper, code-task-flavored, matches the prompt-chip pattern in OpenAI's bundled plugins).
- **Marketplace.json shortDescription** aligned with plugin.json so the install card and the marketplace catalog show consistent copy.
- **README install flow rewritten** to match what actually unblocked end-to-end install: `/plugins` is invoked **inside a live Codex session** (not as a top-level subcommand); user picks the mumo marketplace tab, selects mumo, hits Enter, chooses "Install plugin." Step 5 is "restart or new thread." Step 6 is now an explicit low-cost verification — `codex mcp list` or "Ask mumo to list available models" — before running a real (credit-consuming) deliberation.
- **Author block** now includes `url: "https://mumo.chat"`.
- **Keywords** broadened to `[mcp, deliberation, multi-model, claude, gpt, gemini, panel, architecture, design-review, code-review]`.

Honest postmortem on what unblocked discovery: somewhere across v0.3.0 → v0.3.2 + the in-session `/plugins` realization, mumo became visible. Most plausible single contributor: v0.3.2's restoration of `mcpServers: "./.mcp.json"` in `plugin.json` (which v0.3.1 had removed based on `browser-use` not having it; turns out `computer-use` does, and apparently Codex needs the explicit pointer to attach the MCP server). But the move-to-`plugins/<name>/` (v0.3.0) and `author` object shape (v0.3.1) and `defaultPrompt` array (v0.3.0) were all real shape diffs from canonical too. Not isolating further; leaving the postmortem honest.

## 0.3.2 — 2026-05-05

Manifest fix from comparing against OpenAI's bundled `computer-use` plugin. `plugin.json` now points at the root `.mcp.json` via `mcpServers: "./.mcp.json"`; without that pointer, Codex can discover the plugin shell but may not attach the MCP server/tools.

This corrects v0.3.1's removal of the same field. v0.3.1's reasoning was that OpenAI's `browser-use` plugin doesn't include `mcpServers` in its manifest, so the field looked optional. Sampling a second OpenAI-bundled plugin (`computer-use`) showed `browser-use` is the outlier, and Codex MCP plugins do need the explicit pointer in practice — `browser-use` may have a non-MCP path for its tools, or be relying on a default that doesn't apply to remote HTTP servers. Either way, the v0.3.1 entry's "Codex auto-discovers `.mcp.json` at the plugin root" claim was wrong; treat that line as historical/incorrect.

## 0.3.1 — 2026-05-05

`plugin.json` schema fixes from comparing to OpenAI's `browser-use` plugin manifest at `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/browser-use/.codex-plugin/plugin.json`. Three diffs from the canonical shape:

- **`author` is an object, not a string.** Was `"author": "mumo"`, now `"author": {"name": "mumo"}`. OpenAI's manifest uses the object form, and any strict JSON-schema validator rejects a string here. This is the most likely fatal validation diff.
- **Removed top-level `mcpServers` field.** OpenAI's `browser-use` doesn't reference `.mcp.json` from the manifest; Codex auto-discovers `.mcp.json` at the plugin root. Keeping the manifest field around could be either ignored or rejected depending on schema strictness.
- **Added `interface.capabilities: ["Interactive"]`.** OpenAI uses `["Interactive", "Read", "Write"]`; we declare just `Interactive` since mumo surfaces tools the agent invokes — no filesystem reads/writes from the plugin itself.
- **Added `interface.screenshots: []`** to match OpenAI's shape.

## 0.3.0 — 2026-05-05

Three structural fixes from inspecting OpenAI's bundled marketplace at `~/.codex/.tmp/bundled-marketplaces/openai-bundled` (canonical Codex format on disk; the published docs are partially aspirational). v0.2.x had Codex registering the marketplace but listing zero plugins from it; this fixes that.

- **Plugin moved to repo-root `plugins/<name>/`.** v0.2.x kept the plugin under `.agents/plugins/mumo/` next to `marketplace.json`. OpenAI's bundled marketplace puts plugins at `plugins/<name>/` (repo root) with `marketplace.json` separately at `.agents/plugins/marketplace.json`. The Codex docs implied plugin paths resolve relative to `marketplace.json`'s directory; they actually resolve relative to **repo root**. So our v0.2.x `source.path: "./mumo"` was looking for `<repo>/mumo/`, which didn't exist, and Codex silently dropped the plugin.
- **`source.path` now `./plugins/mumo`** to match the new layout (and OpenAI's convention).
- **`.mcp.json` now wraps in `mcpServers`.** Was `{"mumo": {...}}`, now `{"mcpServers": {"mumo": {...}}}`. The Codex docs showed both forms; the bundled examples uniformly use the wrapped form.
- **`interface.defaultPrompt` is an array.** Was a string; OpenAI bundled manifests use an array. Codex may accept the string but matching the canonical shape removes a guessing axis.

## 0.2.2 — 2026-05-05

Install docs fix. Adding the marketplace and enabling the plugin are two distinct steps in Codex; v0.2.x docs conflated them, so users who ran `codex plugin marketplace add mumo-chat/mumo-codex` and then restarted saw zero mumo tools — the plugin sat in the marketplace catalog but was never enabled.

- **README + install page:** step 3 (Add the marketplace) and step 4 (Enable the plugin via `codex /plugins`) are now separate. `[plugins."mumo@mumo"]` + `enabled = true` is what the user is verifying landed in `~/.codex/config.toml`.
- **Fallback path documented:** for Codex builds where the plugin browser doesn't enable mumo correctly, `codex mcp add mumo --url https://mumo.chat/api/mcp --bearer-token-env-var MUMO_API_KEY` registers the MCP server directly. Tools surface but the skill is skipped — the agent loses the deliberation-loop instructions and has to discover the tools on its own.
- **`codex mcp list`** added to step 5 as the verification step.

## 0.2.1 — 2026-05-05

`marketplace.json` moved to its canonical path `.agents/plugins/marketplace.json` (was at repo root in v0.2.0; Codex still rejected it with `marketplace root does not contain a supported manifest`). Plugin moved alongside it at `.agents/plugins/mumo/`. `source.path` is now `./mumo` (relative to `.agents/plugins/`).

## 0.2.0 — 2026-05-05

Two install-blocker fixes from first user attempt. Structural; the install command shape changes.

- **Repo is now a marketplace, not a bare plugin.** `codex plugin marketplace add owner/repo` requires the repo to contain a `marketplace.json` listing one or more plugins; v0.1.x failed at install with `marketplace root does not contain a supported manifest`. (v0.2.0 placed it at repo root; v0.2.1 moves it to the canonical `.agents/plugins/marketplace.json` after that didn't resolve the error.) The plugin moved into `plugins/mumo/` and `marketplace.json` at the repo root references it via `source.path: "./plugins/mumo"`.
- **Wrong marketplace-source format in README.** v0.1.x used `codex plugin marketplace add github:mumo-chat/mumo-codex`. The CLI accepts `owner/repo`, a full git URL, or a local path — no `github:` shorthand. README and install page now use `codex plugin marketplace add mumo-chat/mumo-codex`. Original form was copied from a planning doc without verifying against the actual CLI parser.
- **Plugin manifest** bumped to `0.2.0` to match the structural change.

## 0.1.2 — 2026-05-05

Setup-doc fix and version reconciliation.

- **README:** added the `npm i -g @openai/codex` prerequisite to step 3. The Codex CLI ships separately from the IDE extension; users who only had the IDE installed hit `zsh: command not found: codex` on the marketplace command.
- **`plugin.json` version:** bumped to `0.1.2` so the plugin manifest matches the CHANGELOG. Through 0.1.1 the manifest read `0.1.0` because the prior bump (launchctl docs) didn't touch behavior. From here on, every CHANGELOG entry comes with a manifest bump.

## 0.1.1 — 2026-05-05

macOS GUI-launch fix in setup docs. Pure documentation; no skill or manifest behavior change.

- **README + SKILL.md:** `launchctl setenv MUMO_API_KEY ...` is now the canonical macOS step. Shell `export` is documented as optional, "if you want terminal sessions to have the key too." Reason: macOS GUI apps launched from Finder/Dock/Spotlight don't inherit shell environment variables, so a Codex IDE extension launched from Finder couldn't see a `MUMO_API_KEY` set only via `~/.zshrc`. `launchctl setenv` puts it in the launchd session that all GUI apps inherit.

## 0.1.0 — 2026-05-05

Initial release. Codex plugin for mumo's MCP server.

- `.codex-plugin/plugin.json` — Codex plugin manifest with `mcpServers` pointer and interface metadata (display name, brand color, default prompt, category).
- `.mcp.json` — HTTP transport against `https://mumo.chat/api/mcp`, `bearer_token_env_var: MUMO_API_KEY`, `enabled_tools` allowlist scoped to mumo's seven tools.
- `skills/mumo/SKILL.md` — kernel teaching the deliberation loop, snippet doctrine, claim-map reading, when-to-invoke triggers, and verification discipline (real session IDs are UUIDs; verify with `list_sessions` if uncertain).
- `skills/mumo/agents/openai.yaml` — Codex-native sidecar with `allow_implicit_invocation: true` and an MCP dependency declaration so Codex prompts for setup on first use.
- `skills/mumo/playbooks/` — four cognitive-shape playbooks: `contested-decision`, `design-review`, `uncertainty-expansion`, `red-team`.
- `skills/mumo/references/` — five reference docs: `claim-maps`, `snippets`, `model-selection`, `synthesis`, `operating-notes`.
- README install steps: export `MUMO_API_KEY`, run `codex plugin marketplace add github:mumo-chat/mumo-codex`, restart Codex.
