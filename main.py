"""Loaf Achieved 图片入口：把仓库内 PNG 写到 /output/entry.png。

原图 3.4MB 超过 1MiB gate，运行时用 Pillow 缩到 1024 内并转 JPEG
质量 88；无 Pillow 时回退为预缩放的 loaf.jpg（同目录）。
"""
import os
import shutil
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


# 修订：预缩放 loaf.jpg 优先，保证 gate 1MiB 内。
def main() -> None:
    here = Path(__file__).resolve().parent
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    small = here / "loaf.jpg"
    if small.exists():
        shutil.copyfile(small, target)
        return
    from PIL import Image

    src = next(here.glob("media-generation-loaf-robot-*.png"))
    img = Image.open(src).convert("RGB")
    img.thumbnail((1024, 1024))
    img.save(target, "JPEG", quality=88)


if __name__ == "__main__":
    main()
