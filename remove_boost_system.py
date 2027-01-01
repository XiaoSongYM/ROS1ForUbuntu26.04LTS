#!/usr/bin/env python3
import re
from pathlib import Path

BOOST_FIND = re.compile(
    r"^[ \t]*(?i:find_package)\s*\(\s*Boost\b(?P<args>[^)]*)\)",
    re.MULTILINE,
)
COMPONENTS = re.compile(
    r"\bCOMPONENTS\b(?P<items>.*?)"
    r"(?=\b(?:OPTIONAL_COMPONENTS|REQUIRED|GLOBAL|NO_POLICY_SCOPE|BYPASS_PROVIDER|REGISTRY_VIEW)\b|$)",
    re.IGNORECASE | re.DOTALL,
)


def remove_boost_system(text):
    def update_find_package(match):
        args = match.group("args")
        components = COMPONENTS.search(args)
        if components is None:
            return match.group(0)

        items = components.group("items")
        names = items.split()
        remaining = [name for name in names if name != "system"]
        if len(remaining) == len(names):
            return match.group(0)

        if remaining:
            leading = items[: len(items) - len(items.lstrip())]
            trailing = items[len(items.rstrip()) :]
            whitespace = re.search(r"\S(\s+)\S", items)
            separator = whitespace.group(1) if whitespace else " "
            replacement = leading + separator.join(remaining) + trailing
            args = (
                args[: components.start("items")]
                + replacement
                + args[components.end("items") :]
            )
        else:
            head = args[: components.start()].rstrip()
            tail = args[components.end() :].lstrip()
            args = head + (" " + tail if tail else "")

        return match.group(0)[: match.start("args") - match.start()] + args + ")"

    return BOOST_FIND.sub(update_find_package, text)


def main():
    src = Path(__file__).resolve().parent / "src"
    for cmake_file in src.rglob("CMakeLists.txt"):
        original = cmake_file.read_text(encoding="utf-8")
        updated = remove_boost_system(original)
        if updated != original:
            cmake_file.write_text(updated, encoding="utf-8")
            print(cmake_file)


if __name__ == "__main__":
    main()
