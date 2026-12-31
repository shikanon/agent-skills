#!/usr/bin/env python3
"""Offline LinkedIn approval preview for LightMao. Never sends or schedules."""
import argparse
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib import parse_linkedin_url, render_approval_card
from lib.url_parser import build_parent_comment_urn


def preview(args):
    text = args.file.read_text(encoding="utf-8") if args.file else args.text
    if not text.strip():
        raise ValueError("The draft is empty")
    if args.kind == "post" and args.target:
        raise ValueError("An original post does not take a target URL")
    if args.kind != "post" and not args.target:
        raise ValueError("A comment or reply requires a target URL")
    if args.top_level_id and (args.kind != "reply" or not re.fullmatch(r"[0-9]+", args.top_level_id)):
        raise ValueError("--top-level-id must be a numeric top-level comment ID for a reply")
    target = args.target or "https://www.linkedin.com/feed/"
    url = urlsplit(target)
    host = url.hostname or ""
    if (url.scheme != "https" or url.username is not None
            or not (host == "linkedin.com" or host.endswith(".linkedin.com"))
            or any(c.isspace() for c in target)):
        raise ValueError("Use a LinkedIn HTTPS URL")
    parsed = parse_linkedin_url(target)
    if args.kind != "post" and not parsed["post_urn"]:
        raise ValueError("Unrecognized LinkedIn post URL")
    if args.kind == "reply" and not parsed["comment_id"]:
        raise ValueError("A reply requires a comment URL")
    if args.kind == "comment" and parsed["comment_id"]:
        raise ValueError("For a top-level comment use a post URL, or specify --kind reply")
    parent = None
    if args.top_level_id:
        parent = build_parent_comment_urn(parsed["post_urn"], args.top_level_id)
    return {
        **parsed,
        "kind": args.kind,
        "target": target,
        "text": text,
        "parentComment": parent,
        "needs_parent_check": args.kind == "reply" and parent is None,
        "card": render_approval_card(kind=args.kind, preview_text=text, target_url=target,
                                     extra_context={"parentComment": parent} if parent else None),
        "sent": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    action = sub.add_parser("preview", help="Render an approval card locally")
    action.add_argument("--kind", choices=("post", "comment", "reply"), required=True)
    action.add_argument("--target", help="URL of post for comment, URL of comment for reply")
    action.add_argument("--top-level-id", help="Verified root comment ID for a threaded reply")
    source = action.add_mutually_exclusive_group(required=True)
    source.add_argument("--text")
    source.add_argument("--file", type=Path, help="UTF-8 text file")
    args = parser.parse_args()
    try:
        print(json.dumps(preview(args), ensure_ascii=False, indent=2))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
