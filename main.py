#!/usr/bin/env python3
"""Entry runner for 'Singa Kapur' (Cerita Pendek Terbaik untuk Animasi AI).

Copies entry.txt — one Indonesian short story, 1-1000 UTF-8 characters —
to the output file the grader reads, $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only; exit 0 on success.
"""

import os
import sys

MAX_CHARS = 1000


def die(message):
    sys.stderr.write("error: " + message + "\n")
    raise SystemExit(1)


def load_story(path):
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        die("cannot read %s: %s" % (path, exc))
    try:
        story = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        die("entry.txt is not valid UTF-8: %s" % exc)
    if not story.strip():
        die("entry.txt is empty or only whitespace")
    if len(story) < 1 or len(story) > MAX_CHARS:
        die("entry must be 1-1000 characters, got %d" % len(story))
    return raw


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if target.endswith("entry.txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    raw = load_story(os.path.join(base, "entry.txt"))
    dest = output_path()
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    try:
        with open(dest, "wb") as handle:
            handle.write(raw)
    except OSError as exc:
        die("cannot write %s: %s" % (dest, exc))


if __name__ == "__main__":
    main()
