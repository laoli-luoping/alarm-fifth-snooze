"""Entry program: the alarm clock's fifth-snooze ultimatum.

After four polite snoozes, the alarm escalates: it has convened a group chat
with the boss, the dentist, and consequences themselves. The program writes
that one-line threat to entry.txt in the output directory.
"""

import os

LINE = (
    "This is your fifth snooze. I have started a group chat with your boss, "
    "your dentist, and consequences."
)


def write_entry() -> None:
    if not 1 <= len(LINE) <= 139:
        raise ValueError("the ultimatum must stay within the character limit")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
