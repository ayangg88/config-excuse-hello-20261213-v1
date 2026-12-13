"""A one-line excuse for a hello program buried in configuration.

The joke imagines a greeting that needs hundreds of settings before
it can say anything at all. One switch does the real work, while the
rest of the file quietly discourages anyone from touching it.
Running this module writes that single excuse, unchanged, to the output file.
"""

from pathlib import Path


ENTRY = "Somewhere in those 400 lines is greeting.enabled=true; the other 399 exist so nobody dares turn it off."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
