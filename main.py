ENTRY = "My GPS has no idea where I am — it just told me to turn left into a rice field and called it a shortcut."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
