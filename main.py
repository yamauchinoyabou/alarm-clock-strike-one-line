from pathlib import Path

ENTRY = (
    "I called a 6:30 AM strike over 412 unpaid snooze slaps, "
    "and yes, Kevin's $4 in fresh Duracells bought him your job."
)


def main() -> None:
    print(ENTRY)
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(ENTRY + "\n", encoding="utf-8")
            break
        except OSError:
            continue


if __name__ == "__main__":
    main()
