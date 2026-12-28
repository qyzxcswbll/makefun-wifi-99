# The last 1% becomes a form needing a countersignature.
# A second router exists only to be unavailable at lunch.
# Deadpan bureaucracy makes the disconnect sound official.
import os

LINE = "I've disconnected your download at 99%: the final 1% needs a second router's signature, and he's out to lunch."


def main():
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
