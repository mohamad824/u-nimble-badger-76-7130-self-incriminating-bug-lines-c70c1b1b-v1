LINE = (
    "BUG: App deleted my draft after I clicked 'Delete draft' three times "
    "and typed DELETE to confirm — clearly the app cannot take a joke."
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
