"""Entry program for the One-Line Recipe for the Perfect Pancakes competition."""

from pathlib import Path

RECIPE = "Mix 1 cup flour, 1 tbsp sugar, 1 tsp baking powder, salt, 3/4 cup buttermilk and 1 egg briefly; rest 10 min, cook on medium, flip when bubbles pop and stay open, then cover the stack with a towel."
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(output_path: Path, text: str) -> None:
    """Write the entry text with a trailing newline to output_path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    """Generate the competition entry file."""
    write_entry(OUTPUT_PATH, RECIPE)


if __name__ == "__main__":
    main()
