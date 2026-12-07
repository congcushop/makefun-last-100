#!/usr/bin/env python3
"""Entry for make.fun bounty: What You'd Do With Your Last $100"""
import os

TEXT = "I'd spend my last $100 on a proper dinner with my mum, because a full stomach and her stories are the only investment that has never once lost money."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
