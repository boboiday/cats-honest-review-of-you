#!/usr/bin/env python3
"""Write the cat's honest review of its human to /output/entry.txt."""
import os

LINE = "He shuts the bathroom door like I haven't paid rent in mice. I sit outside plotting until he opens it. Then I leave."


def confirm_entry(path):
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    body = saved.rstrip("\n")
    if not body:
        raise ValueError("written entry is empty")
    if body != LINE:
        raise ValueError("written entry differs from the chosen line")
    if body.count("\n") != 0:
        raise ValueError("written entry must be one line")
    if not 1 <= len(body) <= 120:
        raise ValueError("written entry must be 1-120 characters")
    return body


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    confirm_entry("/output/entry.txt")
    print(LINE)


if __name__ == "__main__":
    main()
