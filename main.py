import os

# Fixed entry text, revised for flavour and brevity.

ENTRY = "Stir in chili crisp, a jammy egg, and torn nori, then finish with lime so the broth tastes like it simmered all day."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
