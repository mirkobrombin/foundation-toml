"""Packs the toml-test suite into one file.

Usage: main.py <checkout of toml-test>. Each case is a line with its name and
two sizes, then the document, then what it must hold, or nothing when it must
be refused. Values are written with sorted keys, and floats as their bits.
"""

import datetime
import json
import os
import re
import struct
import sys


def fraction(value):
    match = re.match(r"(.*?\d\d:\d\d:\d\d)(?:\.(\d+))?(.*)$", value)
    digits = (match.group(2) or "")[:9].rstrip("0")
    zone = match.group(3).upper().replace("+00:00", "Z").replace("-00:00", "Z")
    return match.group(1).replace(" ", "T").replace("t", "T") + ("." + digits if digits else "") + zone


def written(value):
    if isinstance(value, list):
        return "[" + ",".join(map(written, value)) + "]"
    if set(value) != {"type", "value"} or not isinstance(value["type"], str):
        names = sorted(value, key=lambda name: name.encode())
        return "{" + ",".join(f"{len(n.encode())}:{n}={written(value[n])}" for n in names) + "}"
    kind, held = value["type"], value["value"]
    if kind == "float":
        number = float(held)
        bits = struct.unpack("<Q", struct.pack("<d", number))[0]
        held = "nan" if number != number else str(bits)
    if kind == "string":
        held = f"{len(held.encode())}:{held}"
    if kind in ("datetime", "datetime-local"):
        held = fraction(held)
    if kind == "time-local":
        held = fraction(held)
    return f"{kind} {held}"


tests = os.path.join(sys.argv[1], "tests")
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(tests, "files-toml-1.1.0")) as file:
    names = [line.strip() for line in file if line.strip().endswith(".toml")]
with open(os.path.join(here, "..", "testdata", "suite.bin"), "wb") as out:
    for name in names:
        with open(os.path.join(tests, name), "rb") as file:
            source = file.read()
        want = b""
        if name.startswith("valid"):
            with open(os.path.join(tests, name[:-5] + ".json"), "rb") as file:
                want = written(json.load(file)).encode()
        out.write(f"{name} {len(source)} {len(want)}\n".encode() + source + want)
print(len(names))
