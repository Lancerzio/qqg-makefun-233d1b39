from pathlib import Path

CHAT_NAME = "Judge Bot & Its Unpaid Laugh Track"


def main():
    output_path = Path("/output/entry.txt")
    output_path.write_text(CHAT_NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
