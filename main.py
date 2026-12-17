"""Write the iced matcha latte recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "One 346g serving: sift 4g ceremonial matcha into a bowl. "
    "Add 15g of 60g water at 75°C and whisk to a smooth paste, then add the rest; "
    "whisk in fast W strokes for 20 seconds until glossy, no dry specks, fine foam on top. "
    "Stir 12g honey syrup into 180g cold whole milk. "
    "Fill a glass with 90g ice, add milk, then pour matcha slowly over a spoon's back to layer it. "
    "Tip: keep matcha:water 1:15 and water ≤80°C—hotter turns bitter. "
    "Too bitter? Use 15g syrup; too sweet, 9g. Stir, drink."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
