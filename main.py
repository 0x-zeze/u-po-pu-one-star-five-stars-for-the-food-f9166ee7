#!/usr/bin/env python3
"""Deterministic make.fun entry for One Star, Five Stars for the Food."""

import os
import re
from pathlib import Path

ENTRY = (
    "One star: locals signal joy by slapping their forelimbs together until my "
    "antennae ring, yet hot cinnamon churros genuinely make me wish I had hands to clap."
)
DEFAULT_OUTPUT = "/output/entry.txt"


def get_output_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT") or DEFAULT_OUTPUT)


def validate(text: str) -> bytes:
    if not isinstance(text, str):
        raise ValueError("entry must be a str")
    data = text.encode("utf-8", errors="strict")
    if data.decode("utf-8", errors="strict") != text:
        raise ValueError("entry failed UTF-8 round-trip")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry char count {len(text)} outside 1..200")
    if "\n" in text or "\r" in text or text != text.strip():
        raise ValueError("entry must be a single trimmed line")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    # ponytail: conservative terminator check; upgrade to tokenizer if abbreviations/decimals are ever added
    terminators = re.findall(r"[.!?]+", text)
    clauses = [part for part in re.split(r"[.!?]+", text) if part.strip()]
    if len(terminators) != 1 or len(clauses) != 1:
        raise ValueError(f"entry must be exactly one sentence, found {len(clauses)}")
    return data


def main() -> None:
    data = validate(ENTRY)
    out = get_output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
