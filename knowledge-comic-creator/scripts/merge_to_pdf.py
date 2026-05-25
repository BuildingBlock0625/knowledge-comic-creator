#!/usr/bin/env python3
import argparse
from pathlib import Path


IMAGE_EXTS = {".png", ".jpg", ".jpeg"}


def sorted_images(folder):
    return sorted(
        [p for p in Path(folder).iterdir() if p.suffix.lower() in IMAGE_EXTS and p.name[:2].isdigit()],
        key=lambda p: p.name,
    )


def merge_with_pillow(images, output):
    from PIL import Image

    opened = []
    for path in images:
        img = Image.open(path).convert("RGB")
        opened.append(img)
    if not opened:
        raise RuntimeError("No images to merge")
    first, rest = opened[0], opened[1:]
    first.save(output, save_all=True, append_images=rest)


def merge_with_reportlab(images, output):
    from PIL import Image
    from reportlab.lib.utils import ImageReader
    from reportlab.pdfgen import canvas

    first = Image.open(images[0])
    width, height = first.size
    c = canvas.Canvas(str(output), pagesize=(width, height))
    for path in images:
        img = Image.open(path)
        width, height = img.size
        c.setPageSize((width, height))
        c.drawImage(ImageReader(img.convert("RGB")), 0, 0, width=width, height=height)
        c.showPage()
    c.save()


def merge_with_matplotlib(images, output):
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages
    from PIL import Image

    with PdfPages(output) as pdf:
        for path in images:
            img = Image.open(path).convert("RGB")
            width, height = img.size
            fig = plt.figure(figsize=(width / 100, height / 100), dpi=100)
            ax = fig.add_axes([0, 0, 1, 1])
            ax.imshow(img)
            ax.axis("off")
            pdf.savefig(fig)
            plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Merge comic page images into a PDF.")
    parser.add_argument("comic_dir")
    parser.add_argument("--output")
    args = parser.parse_args()

    comic_dir = Path(args.comic_dir)
    images = sorted_images(comic_dir)
    if not images:
        raise SystemExit(f"No numbered images found in {comic_dir}")

    output = Path(args.output) if args.output else comic_dir / f"{comic_dir.name}.pdf"

    errors = []
    for merger in (merge_with_pillow, merge_with_reportlab, merge_with_matplotlib):
        try:
            merger(images, output)
            print(output)
            return
        except Exception as exc:
            errors.append(f"{merger.__name__}: {exc}")

    raise SystemExit("PDF merge failed:\n" + "\n".join(errors))


if __name__ == "__main__":
    main()
