from pathlib import Path

ENTRY = "The hotel advertised 'blue planet with free oxygen,' but the Wi-Fi was weak, the locals kept asking me for my star sign, and check-out took 4.5 billion years. Would not return."


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
