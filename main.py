import os

TEXT = (
    "Our printer is not down; it is holding your document hostage until "
    "someone finally admits the Wi-Fi password changed in March and was never shared."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
