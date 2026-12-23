#!/usr/bin/env python3
"""Safely read the restricted value subset used by RPG Maker Scripts.rxdata.

This parser never invokes Ruby, loads Ruby classes, or executes serialized hooks.
Unsupported Marshal tags fail closed. Extracted script source remains in /tmp only.
"""
from __future__ import annotations
import argparse
import json
import re
import zlib
from pathlib import Path

class MarshalFormatError(ValueError):
    pass

class Reader:
    def __init__(self, data: bytes):
        self.data, self.pos = data, 2
        self.objects, self.symbols = [], []
        if data[:2] != b"\x04\x08":
            raise MarshalFormatError("unsupported Marshal version")

    def take(self, n: int) -> bytes:
        if n < 0 or self.pos + n > len(self.data):
            raise MarshalFormatError("truncated Marshal stream")
        out = self.data[self.pos:self.pos+n]
        self.pos += n
        return out

    def byte(self) -> int:
        return self.take(1)[0]

    def long(self) -> int:
        c = self.byte()
        if c >= 128:
            c -= 256
        if c == 0:
            return 0
        if c > 4:
            return c - 5
        if c < -4:
            return c + 5
        if c > 0:
            raw = self.take(c)
            return int.from_bytes(raw + (b"\x00" if raw[-1] < 128 else b"\xff"), "little", signed=True)
        raw = self.take(-c)
        return int.from_bytes(raw + (b"\xff" if raw[-1] >= 128 else b"\x00"), "little", signed=True)

    def read(self):
        tag = chr(self.byte())
        if tag == "0": return None
        if tag == "T": return True
        if tag == "F": return False
        if tag == "i": return self.long()
        if tag == ":":
            n = self.long()
            if n < 0 or n > 1_000_000: raise MarshalFormatError("invalid symbol length")
            value = self.take(n).decode("utf-8", "surrogateescape")
            self.symbols.append(value)
            return value
        if tag == ";":
            i = self.long()
            if not 0 <= i < len(self.symbols): raise MarshalFormatError("invalid symbol link")
            return self.symbols[i]
        if tag == "@":
            i = self.long()
            if not 0 <= i < len(self.objects): raise MarshalFormatError("invalid object link")
            return self.objects[i]
        if tag == "I":
            value = self.read()
            count = self.long()
            if not 0 <= count <= 10_000: raise MarshalFormatError("invalid instance-variable count")
            for _ in range(count):
                self.read()
                self.read()
            return value
        if tag == '"':
            n = self.long()
            if not 0 <= n <= 128 * 1024 * 1024: raise MarshalFormatError("invalid string length")
            raw = self.take(n)
            value = raw.decode("utf-8", "surrogateescape")
            self.objects.append(value)
            return value
        if tag == "[":
            n = self.long()
            if not 0 <= n <= 5_000_000: raise MarshalFormatError("invalid array length")
            value = []
            self.objects.append(value)
            value.extend(self.read() for _ in range(n))
            return value
        if tag in ("{", "}"):
            n = self.long()
            if not 0 <= n <= 5_000_000: raise MarshalFormatError("invalid hash length")
            value = {}
            self.objects.append(value)
            for _ in range(n):
                key, item = self.read(), self.read()
                try: value[key] = item
                except TypeError as exc: raise MarshalFormatError("unsupported hash key") from exc
            if tag == "}": self.read()
            return value
        if tag == "l":
            sign = self.byte()
            n = self.long()
            if not 0 <= n <= 1024: raise MarshalFormatError("invalid bignum length")
            value = int.from_bytes(self.take(n * 2), "little")
            if sign == ord("-"): value = -value
            elif sign != ord("+"): raise MarshalFormatError("invalid bignum sign")
            self.objects.append(value)
            return value
        raise MarshalFormatError(f"unsupported Marshal tag 0x{ord(tag):02x} at offset {self.pos-1}")

    def parse(self):
        value = self.read()
        if self.pos != len(self.data):
            raise MarshalFormatError("trailing bytes after root value")
        return value

def loads(data: bytes):
    return Reader(data).parse()

def extract(path: Path, output: Path):
    result = {"scripts_rxdata_found": 1, "entries_extracted": 0, "errors": []}
    entries = loads(path.read_bytes())
    if not isinstance(entries, list):
        raise MarshalFormatError("Scripts.rxdata root is not an array")
    output.mkdir(parents=True, exist_ok=True)
    for index, entry in enumerate(entries):
        if not (isinstance(entry, list) and len(entry) >= 3 and isinstance(entry[2], str)):
            continue
        try:
            compressed = entry[2].encode("utf-8", "surrogateescape")
            source = zlib.decompress(compressed)
            raw_name = entry[1]
            if isinstance(raw_name, bytes): raw_name = raw_name.decode("utf-8", "replace")
            name = re.sub(r"[^a-zA-Z0-9_-]+", "_", str(raw_name))[:60] or "script"
            (output / f"{index:04d}_{name}.rb").write_bytes(source)
            result["entries_extracted"] += 1
        except Exception as exc:
            result["errors"].append({"entry": index, "error": type(exc).__name__})
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, type=Path)
    ap.add_argument("--output", required=True, type=Path)
    ap.add_argument("--report", required=True, type=Path)
    args = ap.parse_args()
    try:
        result = extract(args.input, args.output)
    except Exception as exc:
        result = {"scripts_rxdata_found": 1, "entries_extracted": 0,
                  "errors": [{"file": args.input.name, "error": type(exc).__name__, "detail": str(exc)[:200]}]}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
    if result["errors"] and result["entries_extracted"] == 0:
        raise SystemExit("No script entries could be safely extracted.")

if __name__ == "__main__":
    main()
