"""Entry point: publish the rendered front page to /output/entry.png."""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst_dir = "/output"
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(dst_dir, "entry.png"))
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()
