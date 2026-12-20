ENTRY = (
    "Off the heat, toss the steaming drained noodles with a single egg "
    "yolk until it melts into a silky golden sauce that clings to every "
    "strand and coats your lips."
)


def main():
    assert len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
