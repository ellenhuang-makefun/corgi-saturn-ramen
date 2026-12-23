import os
import shutil


def source_path():
    here = os.path.dirname(
        os.path.abspath(__file__))
    return os.path.join(
        here, "entry.png")


def output_path():
    out = os.environ.get(
        "MAKEFUN_OUTPUT_DIR",
        "/output")
    os.makedirs(out,
        exist_ok=True)
    return os.path.join(
        out, "entry.png")


def main():
    shutil.copyfile(
        source_path(),
        output_path())


if __name__ == "__main__":
    main()
