# Bitcoin next-Friday call: $46,850 on the $48,288 rejection under the $51,086 lower high.
import os

ENTRY = 'BTC next Friday (Dec 18): $46,850, because sellers rejected $48,288 on Dec 12 under the $51,086 lower high, leaving the $46,492 weekly line to be retested.'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
