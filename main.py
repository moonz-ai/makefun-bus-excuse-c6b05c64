"""Write a one-sentence excuse for a bus that drove past its stop.

Running this program writes the excuse, followed by a newline, to
``/output/entry.txt``, creating the output directory if needed.
"""

from pathlib import Path


def main() -> None:
    excuse = "Sorry I'm late — my bus saw me waving at the stop, mistook it for a farewell, and politely drove on so as not to ruin the goodbye."
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(excuse + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
