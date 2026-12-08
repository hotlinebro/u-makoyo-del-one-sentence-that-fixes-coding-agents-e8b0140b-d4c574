import os

SENTENCE = (
    "Before you say a task is done, run the tests for the code you "
    "touched and paste any failing output verbatim instead of "
    "summarizing it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
