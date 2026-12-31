"""Rebuild from the reviewed commit. Run in an upstream clone, output to a new directory."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

REVISION = "b04eff2879d7197150dc0cc62ced638d3f0ddeb8"


def git(*args):
    return subprocess.check_output(["git", *args])


def main(destination):
    (destination / "upstream").mkdir(parents=True)
    (destination / "references").mkdir()
    # Use Git blobs, not checkout files (local changes, CRLF, caches).
    tree = git("ls-tree", "-r", REVISION, "skills").decode("utf-8").splitlines()
    files = {}
    for item in tree:
        mode, kind, oid, path = item.split()
        if mode not in {"100644", "100755"} or kind != "blob":
            raise ValueError(path)
        _, skill, name = path.split("/", 2)
        files.setdefault(skill, {})[name] = oid

    hashes = {}
    for skill, entries in sorted(files.items()):
        data = io.BytesIO()
        with ZipFile(data, "w") as archive:
            for name, oid in sorted(entries.items()):
                member = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                member.create_system = 3
                member.external_attr = 0o100644 << 16
                raw = git("cat-file", "blob", oid)
                archive.writestr(member, raw, compress_type=ZIP_DEFLATED, compresslevel=9)
                if name == "SKILL.md":
                    (destination / "references" / (skill + ".md")).write_bytes(raw)
        (destination / "upstream" / (skill + ".zip")).write_bytes(data.getvalue())
        hashes[skill] = hashlib.sha256(data.getvalue()).hexdigest()

    for name in ("LICENSE", "THIRD_PARTY_NOTICES.md", "requirements.txt", "requirements-codeart.txt"):
        (destination / name).write_bytes(git("show", REVISION + ":" + name))
    print(json.dumps(hashes, indent=4))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
