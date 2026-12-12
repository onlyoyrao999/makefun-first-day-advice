import os

ENTRY = (
    "Tomorrow you won't remember today, so write it down: "
    "leave notes your future self can trust more than its own confidence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
