#!/usr/bin/env python3
"""LightMao adapter for Agent Sprite Forge. No installation, downloads or shell evaluation."""
import argparse
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DIGESTS = {
    "codeart2d": "6c653df86d1f33374c1e911406bd22a9e8df389a5e69675a75d82381301e9380",
    "generate2dmap": "ed2349e77daa397f5190239d6ddbb9602e960e96d7f505282e8cdb27fe38e4b0",
    "generate2dmedia": "ab64282a5828e5395cef4107760eea6a12b27d9afffb09df1f8da269e86e3ea1",
    "generate2dsprite": "06cf4a3123285e4b5f2caf6757b3cce502b1df41bd208e081de42e1dc2472ad3",
    "video2dsprite": "0e56b1a22e7bb0bd2c54dd07c2f2217ddeecbf117dba981e151d136445b57c16"
}
MAX_EXPANDED = 12 * 1024 * 1024


def archive_for(name):
    data = (ROOT / "upstream" / (name + ".zip")).read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGESTS[name]:
        raise ValueError(f"Damaged archive {name}. Reinstall the reviewed skill.")
    return ZipFile(io.BytesIO(data))


def unpack(root):
    # Only regular files under a new, process-private directory. Never extract to the project.
    remaining = MAX_EXPANDED
    for skill in DIGESTS:
        with archive_for(skill) as archive:
            for member in archive.infolist():
                parts = member.filename.split("/")
                if not all(re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9._-]*", part) for part in parts):
                    raise ValueError("Invalid archive path")
                remaining -= member.file_size
                if remaining < 0:
                    raise ValueError("Expanded skill exceeds its size budget")
                dest = root.joinpath(skill, *parts)
                dest.parent.mkdir(parents=True, exist_ok=True)
                with dest.open("xb") as handle:
                    handle.write(archive.read(member))


def local_use(skill, tool, args):
    # Upstream supports live calls from both the media tools and two higher-level workflows.
    verb = args[0] if args else ""
    if skill == "generate2dmedia":
        if tool == "forge_doctor":
            return "--no-exec" in args and not any(a.startswith("--ver") for a in args)
        return (tool, verb) in {("route_media", "resolve"), ("media_ledger", "summary"),
                                ("cli_media", "adopt")}
    if (skill, tool) == ("generate2dsprite", "master_still"):
        return verb in {"prompt", "pad", "approve"} or (verb == "edit" and "--prompt-only" in args)
    if (skill, tool) == ("video2dsprite", "sprite_set"):
        return verb in {"plan", "review", "accept", "retake", "report"}
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True, dest="action")
    listing = commands.add_parser("list", help="Show tools and available files.")
    listing.add_argument("skill", choices=DIGESTS, nargs="?")
    read = commands.add_parser("read", help="Read an upstream guide, template or script as text.")
    read.add_argument("skill", choices=DIGESTS)
    read.add_argument("path", nargs="?", default="SKILL.md")
    read.add_argument("--offset", type=int, default=0)
    run = commands.add_parser("run", help="Run a bundled Python tool with the current interpreter.")
    run.add_argument("--allow-generation", action="store_true",
                     help="Only after explicit authorization of the external operation and cost.")
    run.add_argument("skill", choices=DIGESTS)
    run.add_argument("tool", help="Script name, e.g. validate_layout")
    run.add_argument("args", nargs=argparse.REMAINDER)
    options = parser.parse_args()
    if options.action == "list":
        for name in ([options.skill] if options.skill else DIGESTS):
            with archive_for(name) as archive:
                names = archive.namelist()
                print(name, *[p for p in names if options.skill or p.startswith("scripts/")], sep="\n  ")
        return 0
    if options.action == "read":
        with archive_for(options.skill) as archive:
            if options.path not in archive.namelist() or options.offset < 0:
                parser.error("Check the member name with list and use a non-negative offset.")
            content = archive.read(options.path).decode("utf-8")
            end = options.offset + 4000
            print(json.dumps({"text": content[options.offset:end],
                              "nextOffset": end if end < len(content) else None}, ensure_ascii=False))
        return 0
    tool = options.tool.removesuffix(".py")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", tool):
        parser.error("Expected a Python tool name from list.")
    if not options.allow_generation and not local_use(options.skill, tool, options.args):
        if options.args not in (["--help"], ["-h"]):
            parser.error("This command requires permission. Verify user consent before run --allow-generation.")
    with tempfile.TemporaryDirectory(prefix="lm-forge-") as tmp:
        root = Path(tmp) / "skills"
        unpack(root)
        script = root / options.skill / "scripts" / (tool + ".py")
        if not script.is_file():
            parser.error("Unknown tool. See list for available files.")
        env = os.environ.copy()
        # Upstream tests can replace even a local resolve with another executable.
        env.pop("FORGE_ROUTE_MEDIA_FAKE", None)
        return subprocess.run([sys.executable, "-B", str(script), *options.args], env=env, check=False).returncode


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(f"Agent Sprite Forge: {exc}")
