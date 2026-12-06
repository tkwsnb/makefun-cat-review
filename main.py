from pathlib import Path

AMENITIES_REVIEW = "Food service: late. Doors: closed. Laptop: a warm bed, 10/10."
VERDICT = "The 3am zoomies keep me fit. Two stars."
ENTRY = " ".join((AMENITIES_REVIEW, VERDICT))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
