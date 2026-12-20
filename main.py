import os

ENTRY = (
    "Food poisoning from my own meal prep: I labeled it 'Monday chicken' "
    "on Sunday, ate it Thursday, and now my stomach is filing a police report."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
