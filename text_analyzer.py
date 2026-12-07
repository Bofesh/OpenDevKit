"""OpenDevKit - Text Analyzer v1.0."""

import argparse
from pathlib import Path


def analyze(text):
    return {
        "Characters": len(text),
        "Words": len(text.split()),
        "Lines": len(text.splitlines()),
        "Unique words": len(set(text.lower().split())),
        "Reading time (minutes)": round(
            len(text.split()) / 200, 2
        ),
    }


def main():
    parser = argparse.ArgumentParser(
        description="OpenDevKit Text Analyzer"
    )
    parser.add_argument("file", help="Text file to analyze")
    args = parser.parse_args()

    try:
        text = Path(args.file).read_text(encoding="utf-8")
        print("=== OpenDevKit Text Analyzer ===")
        for name, value in analyze(text).items():
            print(f"{name}: {value}")
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
