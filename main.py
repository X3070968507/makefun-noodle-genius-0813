import os

ENTRY = 'Crack a jammy egg and a spoon of chili crisp into the hot broth, then finish with spring onion — silky yolk, smoky heat, and crunch turn instant noodles into a proper meal.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
