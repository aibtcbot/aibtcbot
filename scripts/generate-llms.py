#!/usr/bin/env python3
"""Generate the English and Chinese AiBTC reading files from the MkDocs sources."""

import argparse
from pathlib import Path, PurePosixPath
import posixpath
import re

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = "https://aibtc.io/"
SWAPS = "docs/guide/03-swap.md"
BUILD = "docs/build-tools.md"
MARKET_DATA = "## AiBTC public market data"
INTRO_START = "<!-- llms-intro:start -->"
INTRO_END = "<!-- llms-intro:end -->"

# Keep swap structure and asset context in the first reading window. Use the
# original English page where the site has no Chinese counterpart.
PAGES = (
    "docs/aibtc-asset.md",
    "docs/atom-unit.md",
    "docs/guide/01-accounts-wallets-addresses.md",
    SWAPS,
    "docs/guide/04-smart-covenant-liquidity.md",
    "docs/guide/02-create-launch.md",
    "docs/guide/05-aibtc-core.md",
    "docs/guide/06-explorer-agents.md",
    "docs/ai-verify.md",
    "docs/ai-room.md",
    BUILD,
    "docs/code-examples.md",
    "docs/wallet-signatures.md",
    "docs/reference-proof.md",
    "docs/audit-and-open-source.md",
    "docs/verification/README.md",
    "docs/verification/METHOD_v2.en.md",
    "docs/verification/PROMPT.en.md",
    "docs/verification/PUBLIC_ENDPOINTS.md",
    "docs/verification/WHAT_AN_AI_CAN_CHECK.md",
    "docs/airdrop-lookup.md",
    "docs/support.md",
    "README.md",
    "FAQ.md",
    "docs/terminology.md",
)


def page_url(path):
    file = PurePosixPath(path)
    if file.name == "README.md":
        path = "" if file.parent == PurePosixPath(".") else f"{file.parent}/"
    elif file.suffix == ".md":
        path = f"{file.with_suffix('')}/"
    return ORIGIN + path


def canonical_links(path, body):
    def absolute(match):
        target = match[0]
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:|^//", target):
            return target
        target_path, anchor, fragment = target.partition("#")
        if not target_path:
            return page_url(path) + anchor + fragment
        if target_path.startswith("/"):
            resolved = target_path.lstrip("/")
        else:
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), target_path))
        return page_url(resolved) + anchor + fragment

    fence = None
    result = []
    for line in body.splitlines(keepends=True):
        marker = re.match(r"^\s*([\x60]{3,}|~{3,})", line)
        if marker:
            token = marker[1]
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
        elif fence is None:
            line = re.sub(r"(?<=\]\()[^\s)<>]+", absolute, line)
        result.append(line)
    return "".join(result).strip("\n")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def localized(path, prefix):
    translated = prefix + path
    return translated if (ROOT / translated).is_file() else path


def titled_page(path, body, prefix):
    label = "英文原文：" if prefix and not path.startswith("zh/") else "Source: "
    return f"{label}{page_url(path)}\n\n{canonical_links(path, body)}"


def render(prefix):
    readme = read(prefix + "README.md")
    before, intro_start, rest = readme.partition(INTRO_START)
    introduction, intro_end, after = rest.partition(INTRO_END)
    if not intro_start or not intro_end or not introduction.strip():
        raise ValueError(f"{prefix}README.md must contain the full LLMS introduction")
    index = read(prefix + "llms.txt").split("\n\n")
    identity = [p for p in index if p.startswith("This file describes AiBTC.BOT")]
    if len(identity) != 1:
        raise ValueError(f"{prefix}llms.txt must identify AiBTC.BOT once")
    swaps = prefix + SWAPS
    swap_heading = "区块 Swap 的 PSBT 结构" if prefix else "Block Swap PSBT structure"
    structure = re.search(rf"^### {re.escape(swap_heading)}\n.*?(?=^### |^## )", read(swaps), re.M | re.S)
    if not structure:
        raise ValueError(f"PSBT structure is missing in {swaps}")
    sections = [
        "# AiBTC",
        introduction.strip(),
        *[p for p in index if p.startswith("1 liquidity pool, 2 Swaps:")],
        identity[0],
        titled_page(swaps, structure[0].rstrip(), prefix),
    ]
    for page in PAGES:
        path = localized(page, prefix)
        body = read(path)
        if page == "README.md":
            body = before.rstrip() + "\n\n" + after.lstrip()
        elif page == BUILD and MARKET_DATA in body:
            body = body.split(MARKET_DATA, 1)[0].rstrip()
        sections.append(titled_page(path, body, prefix))

    _, separator, reference = read(BUILD).partition(MARKET_DATA)
    if not separator:
        raise ValueError(f"{MARKET_DATA} section is missing in {BUILD}")
    sections.append(titled_page(BUILD, separator + reference, prefix))
    return ("\n\n".join(sections) + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail when either committed file is stale")
    args = parser.parse_args()
    for prefix in ("", "zh/"):
        name = prefix + "llms-full.txt"
        output = ROOT / name
        generated = render(prefix)
        if args.check:
            if not output.is_file() or output.read_bytes() != generated:
                parser.exit(1, f"{name} is stale. Run python3 scripts/generate-llms.py.\n")
        else:
            output.write_bytes(generated)
        print(f"{name}: {len(generated)} bytes")


if __name__ == "__main__":
    main()
