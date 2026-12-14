import os

LINE = "Marcus hit snooze 9 times, so at 7:42 I went silent and let him snore through his own wedding, and saved my last 3% battery to light up: told you."


def main():
    os.makedirs("/output", mode=0o755, exist_ok=True)
    try:
        os.chmod("/output", 0o755)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    try:
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
