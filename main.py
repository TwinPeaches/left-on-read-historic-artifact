"""Write the bounty entry sentence to entry.txt in the configured output directory."""

import os

DEFAULT_OUT_DIR = "/output"
OUT_DIR = os.environ.get("ENTRY_OUT_DIR", DEFAULT_OUT_DIR)
ENTRY_TEXT = (
    "I didn't leave you on read \u2014 I was waiting for the perfect moment to reply, "
    "and then your message became a historic artifact."
)


def validate_entry(text: str) -> None:
    """Raise ValueError unless text is a single line of 1 to 200 characters."""
    if not (1 <= len(text) <= 200) or "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line of 1 to 200 characters.")


def build_output_path(out_dir: str) -> str:
    """Return the path to entry.txt inside the output directory."""
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    # Ensure the target directory exists before writing the UTF-8 entry without a trailing newline.
    validate_entry(ENTRY_TEXT)
    os.makedirs(OUT_DIR, exist_ok=True)
    entry_path = build_output_path(OUT_DIR)
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
