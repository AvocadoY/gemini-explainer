import argparse
import asyncio
import json
import logging
from pathlib import Path

from gemini_client import TIME_OUT, explain_all_slides
from pptx_parser import extract_slides_text


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the Gemini Explainer CLI.

    Returns:
        Parsed command-line arguments containing pptx_path and timeout.
    """
    parser = argparse.ArgumentParser(
        description="Explain PowerPoint slides using Google Gemini."
    )
    parser.add_argument(
        "pptx_path",
        type=str,
        help="Path to the input .pptx presentation file.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=TIME_OUT,
        help=f"Request timeout per slide in seconds (default: {TIME_OUT}).",
    )
    return parser.parse_args()


def save_explanations_to_json(
    pptx_path: str | Path,
    explanations: list[dict[str, str | None]],
) -> Path:
    """Save the list of slide explanations to a JSON file matching the presentation name.

    Args:
        pptx_path: Path to the original .pptx presentation.
        explanations: List of slide dictionaries enriched with explanations.

    Returns:
        Path to the newly created .json output file.
    """
    output_path = Path(pptx_path).with_suffix(".json")
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(explanations, file, indent=2, ensure_ascii=False)
    return output_path


async def run(pptx_path: str, timeout: float = TIME_OUT) -> Path:
    """Extract slides, generate explanations asynchronously, and save them as JSON.

    Args:
        pptx_path: Path to the input .pptx presentation file.
        timeout: Maximum seconds to wait per slide request.

    Returns:
        Path to the generated .json file.
    """
    slides = extract_slides_text(pptx_path)
    explanations = await explain_all_slides(slides, timeout=timeout)
    return save_explanations_to_json(pptx_path, explanations)


def main() -> None:
    """Entry point for the command-line interface."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    )
    args = parse_args()
    output_path = asyncio.run(run(args.pptx_path, timeout=args.timeout))
    print(f"Saved explanations to {output_path}")


if __name__ == "__main__":
    main()