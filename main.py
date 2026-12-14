import os

LINE = (
    "Grandma’s crispy carnitas: salt the pork and leave it uncovered "
    "in the fridge overnight. Shatteringly crisp edges, tender middle, "
    "and one less thing to blame on the salsa."
)
LIMIT = 200


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
