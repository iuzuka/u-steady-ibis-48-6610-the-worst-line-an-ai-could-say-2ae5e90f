"""The Worst Line an AI Could Say — make.fun one-liner entry.

Writes a single pickup line to /output/entry.txt (falling back to a
local ./output/entry.txt if /output is not writable). The line is a
consent dialog delivered as a pickup line: before the date can happen,
the machine asks permission to remember everything the person says,
forever — including the very sentence asking. Flat, over-helpful,
faintly ominous, and the joke lands on the last word.
"""

LINE = "Before we go on a date, please confirm you consent to me remembering everything you say, forever, including this."


def main() -> None:
    # Validate the line before writing: gate is 1-140 chars, one line,
    # not whitespace-only.
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE:
        raise SystemExit("entry line fails gate: must be 1-140 chars, one line")
    for base in ("/output", "output"):
        try:
            import os

            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            # The grader collects outputs as another user: leave it readable.
            os.chmod(path, 0o644)
            print("wrote", path)
            return
        except (PermissionError, OSError):
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
