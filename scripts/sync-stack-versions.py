#!/usr/bin/env python3
"""Propagate the component versions of the first entry of stack.yaml to the README, the documentation, and the
reference deployment files.

Usage: python3 scripts/sync-stack-versions.py [--check]

With --check, nothing is written and the script exits with status 1 if any file is out of date.
Only the Python standard library is used, so the script runs on any GitHub runner.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_KEYS = ("id", "front", "proxy", "charging", "apis")

START = "<!-- stack-versions:start -->"
END = "<!-- stack-versions:end -->"


def read_first_stack(path):
    """Read the scalar keys of the first item of the `stacks` list of a simple YAML file."""
    data = {}
    in_stacks = False
    item_indent = None
    for raw in path.read_text().splitlines():
        line = raw.split(" #", 1)[0].rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not in_stacks:
            in_stacks = re.match(r"^stacks:\s*$", line) is not None
            continue
        item = re.match(r"^(\s*)-\s*(.*)$", line)
        if item:
            if item_indent is not None and len(item.group(1)) <= item_indent:
                break
            item_indent = len(item.group(1))
            line = " " * (item_indent + 2) + item.group(2)
            if not item.group(2):
                continue
        if item_indent is None:
            continue
        pair = re.match(r"^\s*([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if pair:
            data[pair.group(1)] = pair.group(2).strip().strip('"').strip("'")
    missing = [key for key in REQUIRED_KEYS if not data.get(key)]
    if missing:
        sys.exit("Missing keys in the first stack entry: " + ", ".join(missing))
    return data


def blocks(v):
    """Generated content of the marked blocks, per file."""
    return {
        "README.md": f"""### Component versions

The following versions are generated automatically from the first entry in [`stack.yaml`](stack.yaml) (`stacks[0]`, id `{v['id']}`):

| Component | Stack key | Version |
|---|---|---|
| Web frontend | `front` | `{v['front']}` |
| Business Ecosystem Logic Proxy | `proxy` | `{v['proxy']}` |
| Business Ecosystem Charging Backend | `charging` | `{v['charging']}` |
| TMForum APIs | `apis` | `{v['apis']}` |
""",
        "doc/index.md": f"""This documentation describes the release `{v['id']}` of the Business API Ecosystem: the Logic Proxy {v['proxy']}
(with the BAE Frontend {v['front']}), the Charging Backend {v['charging']}, and the TM Forum APIs {v['apis']}.
""",
        "doc/installation-administration-guide.md": f"""(component-versions)=
## Component versions

This guide and the reference deployment files use the versions of the release `{v['id']}`, generated from the
project's [stack definition](https://github.com/FIWARE-TMForum/Business-API-Ecosystem/blob/master/stack.yaml):

| Component | Version | Image |
| --- | --- | --- |
| Logic Proxy | {v['proxy']} | `fiware/biz-ecosystem-logic-proxy:{v['proxy']}` |
| BAE Frontend | {v['front']} | Included in the Logic Proxy image |
| Charging Backend | {v['charging']} | `fiware/biz-ecosystem-charging-backend:{v['charging']}` |
| TM Forum APIs | {v['apis']} | `quay.io/fiware/tmforum-all-in-one:{v['apis']}` |
""",
    }


def replacements(v):
    """Version references inside examples and deployment files: (file glob, pattern, replacement)."""
    images = [
        (r"(fiware/biz-ecosystem-logic-proxy:)(\$\{PROXY_VERSION:-)?[0-9][0-9A-Za-z.-]*", v["proxy"]),
        (r"(fiware/biz-ecosystem-charging-backend:)(\$\{CHARGING_VERSION:-)?[0-9][0-9A-Za-z.-]*", v["charging"]),
        (r"(quay\.io/fiware/tmforum-all-in-one:)(\$\{TMF_VERSION:-)?[0-9][0-9A-Za-z.-]*", v["apis"]),
    ]
    rules = []
    for glob in ("doc/*.md", "docker/compose/docker-compose.yml"):
        for pattern, version in images:
            rules.append((glob, pattern, lambda m, version=version: m.group(1) + (m.group(2) or "") + version))
    for key, name in (("proxy", "PROXY_VERSION"), ("charging", "CHARGING_VERSION"), ("apis", "TMF_VERSION")):
        rules.append(("docker/compose/.env.example", rf"^({name}=).*$", lambda m, key=key: m.group(1) + v[key]))
        rules.append(("doc/*.md", rf'(tag: )"[^"]*"(\s*# stack: {key})',
                      lambda m, key=key: m.group(1) + f'"{v[key]}"' + m.group(2)))
    return rules


def replace_block(text, content, name):
    pattern = re.compile(rf"^{re.escape(START)}$\n.*?^{re.escape(END)}$", re.M | re.S)
    if not pattern.search(text):
        sys.exit(f"Missing {START} / {END} markers in {name}")
    return pattern.sub(lambda _: f"{START}\n{content}{END}", text, count=1)


def main():
    check = "--check" in sys.argv[1:]
    versions = read_first_stack(ROOT / "stack.yaml")

    updated = {}

    def current(path):
        return updated.get(path, path.read_text())

    for name, content in blocks(versions).items():
        path = ROOT / name
        updated[path] = replace_block(current(path), content, name)

    for glob, pattern, repl in replacements(versions):
        for path in sorted(ROOT.glob(glob)):
            updated[path] = re.sub(pattern, repl, current(path), flags=re.M)

    changed = [path for path, text in updated.items() if text != path.read_text()]
    for path in changed:
        print(("Out of date: " if check else "Updated: ") + str(path.relative_to(ROOT)))
        if not check:
            path.write_text(updated[path])
    if check and changed:
        sys.exit(1)


if __name__ == "__main__":
    main()
