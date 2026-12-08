#!/usr/bin/env python3
"""Build the ZIP that the OpenAI plugin directory portal accepts.

The portal does not accept the plugin folder as it ships to Codex. It wants
the same files plus two derived ones, and rejects two things the Codex
install needs. This script makes that package from `plugins/mumo/` and checks
it, so the upload never fails on a rule we have already met.

    python3 scripts/build-openai-zip.py [--demo-url URL] [--out PATH]

What the portal's upload check enforces (each one failed an upload once):

1. No `interface.screenshots` in any manifest ("Remove `interface.screenshots`
   from the plugin manifest"). The portal has no screenshot field and
   OpenAI's docs name none: the listing is the name, icon, descriptions and
   starter prompts. The image files stay out of the ZIP too.
2. A root `mcp.json` that declares the server for "App setup":
   `type: streamable-http`, the URL, and sign-in under
   `extensions["com.openai"].auth` with `authorizationUrl`, `tokenUrl` and
   `client.mode` (see OAUTH below; `type: oauth` alone is incomplete). It must NOT carry `enabled_tools`
   ("App setup does not support these MCP settings: enabled_tools"). Without
   this file the check reads `.mcp.json` and rejects its `enabled_tools`.
3. A root `plugin.json` in the agent-plugins format: the Codex manifest with
   `skills` and `mcpServers` dropped and `interface` moved under
   `extensions["com.openai"]`.
4. `extensions["com.openai"].review.prompts`: the positive test prompts as a
   plain list, beside `test_cases`.
5. `review.demo_recording_url`: required before the package can be submitted
   for review. Pass it with `--demo-url`, or enter it in the portal.

The ZIP only DESCRIBES the server. The live connection is made in the portal:
MCPs > Connect, domain verification, sign-in, then a tool scan. A ZIP uploaded
by hand into the ChatGPT desktop app has no such connection: its server row
shows with nothing behind it and the tools are unavailable, unless the same
URL was added first with "Add custom MCP server". A test on a machine that
ever added that custom server proves nothing about a fresh install.

The Codex files (`.codex-plugin/plugin.json`, `.mcp.json`) go in unchanged
apart from rule 1, so the package still installs in Codex.

Documented limits checked here: starter prompts (at most 3, unique, one line,
128 characters, no `@`), short description 30, long description 4,000,
description 1,024, keywords 25, skill description 1,024, five positive and
three negative test cases, a square logo, HTTPS URLs.

A package under review cannot be replaced: cancel the review or wait for its
decision before uploading.
"""

import argparse
import copy
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PLUGIN = REPO / "plugins" / "mumo"
SKIP_NAMES = {".DS_Store"}

# mumo's sign-in endpoints, as published at
# https://mumo.authkit.app/.well-known/oauth-authorization-server. OpenAI
# requires them in the package "even if your provider publishes them in
# discovery metadata"; with only `type: oauth` the installed plugin lists the
# server but offers no way to connect it.
OAUTH = {
    "type": "oauth",
    "authorizationUrl": "https://mumo.authkit.app/oauth2/authorize",
    "tokenUrl": "https://mumo.authkit.app/oauth2/token",
    # `cimd`, never `dcr`: mumo recognises ChatGPT and Codex by their published
    # client id (https://chatgpt.com/oauth/client.json). A dynamically
    # registered client has a random id, which mumo treats as an unknown app:
    # no round viewer, an "unverified app" connect screen, and the API default
    # panel instead of the chat one.
    "client": {"mode": "cimd"},
}


def fail(msg):
    sys.exit(f"build-openai-zip: {msg}")


def dumps(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def png_size(data):
    return struct.unpack(">II", data[16:24])


def build(demo_url):
    codex = json.loads((PLUGIN / ".codex-plugin" / "plugin.json").read_text())
    mcp = json.loads((PLUGIN / ".mcp.json").read_text())

    codex["interface"].pop("screenshots", None)
    review = codex["extensions"]["com.openai"]["review"]
    review["prompts"] = [c["prompt"] for c in review["test_cases"]["positive"]]
    if demo_url:
        review["demo_recording_url"] = demo_url

    root = {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"}
    for key, value in codex.items():
        if key not in ("skills", "mcpServers", "interface", "extensions"):
            root[key] = value
    root["extensions"] = copy.deepcopy(codex["extensions"])
    root["extensions"]["com.openai"]["interface"] = copy.deepcopy(codex["interface"])

    if len(mcp["mcpServers"]) != 1:
        fail("the portal connects exactly one MCP server per plugin")
    root_mcp = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {
            name: {
                "type": "streamable-http",
                "url": server["url"],
                "extensions": {"com.openai": {"auth": copy.deepcopy(OAUTH)}},
            }
            for name, server in mcp["mcpServers"].items()
        },
    }

    files = {
        "plugin.json": dumps(root).encode(),
        "mcp.json": dumps(root_mcp).encode(),
        ".codex-plugin/plugin.json": dumps(codex).encode(),
    }
    screenshots = re.compile(r"^assets/screenshot-")
    for path in sorted(PLUGIN.rglob("*")):
        rel = path.relative_to(PLUGIN).as_posix()
        if not path.is_file() or path.name in SKIP_NAMES or rel in files:
            continue
        if screenshots.match(rel):
            continue
        files[rel] = path.read_bytes()
    return codex, root, root_mcp, files


def check(codex, root, root_mcp, files):
    problems = []

    def need(ok, msg):
        if not ok:
            problems.append(msg)

    iface = codex["interface"]
    ext = codex["extensions"]["com.openai"]
    need("screenshots" not in iface, "interface.screenshots must not be in the manifest")
    need("screenshots" not in root["extensions"]["com.openai"]["interface"], "root manifest carries screenshots")
    need(not any(n.startswith("assets/screenshot-") for n in files), "screenshot files are in the ZIP")
    need(re.fullmatch(r"\d+\.\d+\.\d+", codex["version"]), "version is not MAJOR.MINOR.PATCH")
    need(len(codex["description"]) <= 1024, "description over 1,024 characters")
    need(len(iface["displayName"]) <= 30, "displayName over 30 characters")
    short = iface["shortDescription"]
    need(len(short) <= 30 and "\n" not in short, "shortDescription over 30 characters or not one line")
    need(len(iface["longDescription"]) <= 4000, "longDescription over 4,000 characters")
    prompts = iface["defaultPrompt"]
    need(len(prompts) <= 3 and len(set(prompts)) == len(prompts), "at most 3 unique starter prompts")
    for p in prompts:
        need(0 < len(p) <= 128 and "\n" not in p and "@" not in p, f"starter prompt breaks a rule ({len(p)} chars): {p[:50]}…")
    need(len(codex["keywords"]) <= 25, "more than 25 keywords")
    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        need(str(iface.get(key, "")).startswith("https://"), f"interface.{key} must be an HTTPS URL")
    for key in ("logo", "composerIcon"):
        ref = iface.get(key, "")
        data = files.get(ref[2:]) if ref.startswith("./") else None
        need(data is not None, f"interface.{key} must be a ./ path to a file in the package")
        if data and ref.endswith(".png"):
            w, h = png_size(data)
            need(w == h and 48 <= w <= 4096, f"interface.{key} must be square, 48 to 4,096 px (is {w}x{h})")
    cases = ext["review"]["test_cases"]
    need(len(cases["positive"]) == 5 and len(cases["negative"]) == 3, "review needs exactly 5 positive and 3 negative test cases")
    for c in cases["positive"]:
        need({"description", "prompt", "tools_triggered", "expected_behavior"} <= set(c), "a positive test case is missing a field")
    for c in cases["negative"]:
        need({"description", "prompt"} <= set(c), "a negative test case is missing a field")
    need(not {"test_credentials", "reviewer_instructions"} & set(ext["review"]), "review carries a key the portal rejects")
    need(all(re.fullmatch(r"[A-Z]{2}", c) for c in ext["publication"]["countries"]), "countries must be uppercase codes")
    for server in root_mcp["mcpServers"].values():
        need(server["url"].startswith("https://"), "MCP server URL must be HTTPS")
        need("enabled_tools" not in server and "headers" not in server, "root mcp.json carries a setting App setup rejects")
        auth = server["extensions"]["com.openai"]["auth"]
        for key in ("authorizationUrl", "tokenUrl"):
            need(str(auth.get(key, "")).startswith("https://"), f"auth.{key} must be an HTTPS URL")
        mode = auth.get("client", {}).get("mode")
        need(mode == "cimd", "auth.client.mode must be cimd (a dcr client is an unknown app to mumo: no viewer)")
    skill = files["skills/mumo/SKILL.md"].decode()
    front = skill.split("---")[1]
    desc = re.search(r"^description:\s*(.+)$", front, re.M)
    need(desc and len(desc.group(1).strip().strip('"')) <= 1024, "skill description missing or over 1,024 characters")
    yaml = files["skills/mumo/agents/openai.yaml"].decode()
    need("display_name:" in yaml and "short_description:" in yaml, "openai.yaml needs display_name and short_description")
    need(len(files) <= 5000, "more than 5,000 entries")
    if problems:
        fail("package would be rejected:\n  - " + "\n  - ".join(problems))


def main():
    parser = argparse.ArgumentParser(description="Build the OpenAI plugin directory ZIP.")
    parser.add_argument("--demo-url", help="reviewer-accessible video URL for review.demo_recording_url")
    parser.add_argument("--out", help="output path (default: dist/mumo-openai-<version>.zip)")
    args = parser.parse_args()
    if args.demo_url and not args.demo_url.startswith("https://"):
        fail("--demo-url must be an HTTPS URL")

    codex, root, root_mcp, files = build(args.demo_url)
    check(codex, root, root_mcp, files)

    out = Path(args.out) if args.out else REPO / "dist" / f"mumo-openai-{codex['version']}.zip"
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(files):
            archive.writestr(zipfile.ZipInfo(name, date_time=(2020, 1, 1, 0, 0, 0)), files[name], zipfile.ZIP_DEFLATED)
    print(f"wrote {out} ({out.stat().st_size:,} bytes, {len(files)} files, version {codex['version']})")
    if not args.demo_url:
        print("no demo video URL in the package: enter it in the portal, or rebuild with --demo-url")
    print("screenshots are not in the package: the directory listing does not take them")


if __name__ == "__main__":
    main()
