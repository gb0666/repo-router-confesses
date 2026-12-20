import os

# One-line router confession, within the 280-char cap.
ENTRY = "I don't die at night; I clock out at 9 because your 47 tabs and one movie have been yelling at me since dinner."

def main():
    assert "\n" not in ENTRY and 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
