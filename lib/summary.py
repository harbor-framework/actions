"""A Markdown step summary of `harbor lint --output-format github` output.

    python3 -I summary.py ANNOTATIONS TASK_COUNT >> "$GITHUB_STEP_SUMMARY"

GitHub shows only the first 10 error annotations of a step inline, so the
summary lists every finding.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote


def findings(text: str) -> list[str]:
    """Each `::error` annotation as `file:line:col [rule]: message`."""
    lines = []
    for raw in text.split("\n"):
        if not raw.startswith("::error ") or "::" not in raw[8:]:
            continue
        head, message = raw[8:].split("::", 1)
        props = dict(item.split("=", 1) for item in head.split(",") if "=" in item)
        location = unquote(props.get("file", ""))
        for key in ("line", "col"):
            if key in props:
                location += f":{props[key]}"
        rule = unquote(props.get("title", "")).removeprefix("harbor lint: ")
        lines.append(f"{location} [{rule}]: {unquote(message)}")
    return lines


def summary(text: str, tasks: int) -> str:
    found = findings(text)
    count = len(found)
    out = ["### harbor lint", ""]
    if not found:
        out.append(f"Linted {tasks} changed task(s): 0 findings.")
        return "\n".join(out)
    if count > 10:
        out.append(
            f"Linted {tasks} changed task(s): {count} findings (GitHub shows only "
            "the first 10 inline annotations; all findings are listed below)."
        )
    else:
        out.append(f"Linted {tasks} changed task(s): {count} finding(s), annotated on the diff.")
    body = "\n".join(found)
    fence = "`" * max(3, max((len(m) for m in re.findall(r"`+", body)), default=0) + 1)
    out += ["", f"{fence}text", body, fence]
    return "\n".join(out)


def main() -> int:
    print(summary(Path(sys.argv[1]).read_text(), int(sys.argv[2])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
