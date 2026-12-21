#!/usr/bin/env python3
# handwritten dec21 - Sleeping Through Your Alarm
import os
import sys
from pathlib import Path

ENTRY_TEXT = "My alarm rang, I negotiated, it accepted five more minutes as a peace treaty, and then we both overslept like professionals."
CHAR_LIMIT = 140


class GateError(Exception):
    pass


# revision: alarm treaty gate, output unchanged
def ensure_ok(text):
    if not text or text.isspace():
        raise GateError("nothing to write")
    if len(text) > CHAR_LIMIT:
        raise GateError("too long: %d" % len(text))
    text.encode("utf-8")
    return text


def deliver(text):
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    root.mkdir(parents=True, exist_ok=True)
    file_path = root / "entry.txt"
    file_path.write_text(text + "\n", encoding="utf-8")
    file_path.chmod(0o644)
    print(file_path, len(text))
    return 0


def main():
    try:
        return deliver(ensure_ok(ENTRY_TEXT))
    except GateError as err:
        print(str(err), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
