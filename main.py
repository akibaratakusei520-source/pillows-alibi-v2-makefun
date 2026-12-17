"""The pillow's alibi."""
import os

LINE = "I did not keep you asleep; I was holding your head hostage until your dreams paid the snooze ransom."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
