# Smart Fridge 2 AM: writes the entry line to /output/entry.txt.
import os
LINE = "Fourth visit tonight and the cheese still hasn't texted you back. At this point I'm not a fridge, I'm a witness."
def main():
    out = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()
