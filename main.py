import os

LINE = "I've rung five times; the blanket has custody now, so I'll tell your 9 a.m. meeting it was a warm hostage situation."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
