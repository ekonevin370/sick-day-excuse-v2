import os

LINE = "Sorry, can't come in: my cat is asleep on my chest, and moving him would violate the ancient law we both just invented."


def main() -> None:
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
