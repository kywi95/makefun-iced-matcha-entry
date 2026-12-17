"""Entry for The Perfect Iced Matcha Latte in Grams on make.fun."""
import os

# Guard: keep the entry within the bounty brief limits.
ENTRY = "4g ceremonial matcha, sifted. Whisk with 55g water at 75°C in a W motion for 20 seconds until glossy foam forms. Stir 11g honey into 170g cold oat milk, pour over 110g ice, then float the matcha slowly over the back of a spoon for clean layers. Tip: never use boiling water—it turns matcha bitter; 75°C keeps it sweet and vivid."

def main():
    assert 1 <= len(ENTRY) <= 500, "entry must be 1-500 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
