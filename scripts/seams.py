#!/usr/bin/env python3
"""Review cuts as outgoing frame, 50% overlay, and incoming frame.

Supply the zero-based first frame of each new shot. Requires FFmpeg and Pillow.
"""
import argparse
from pathlib import Path
import subprocess
import tempfile

from PIL import Image, ImageDraw


def extract(video, numbers, directory):
    select = "+".join(f"eq(n,{n})" for n in numbers)
    filters = f"select='{select}',scale=420:420:force_original_aspect_ratio=decrease"
    subprocess.run([
        "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(video),
        "-map", "0:V:0", "-vf", filters, "-fps_mode", "passthrough",
        "-frames:v", str(len(numbers)), str(directory / "%06d.png")
    ], check=True)
    paths = sorted(directory.glob("*.png"))
    if len(paths) != len(numbers):
        raise ValueError(f"Could not read frame {numbers[len(paths)]}. Check the cut list.")
    frames = {}
    for number, path in zip(numbers, paths):
        with Image.open(path) as image:
            frames[number] = image.convert("RGB")
    return frames


def sheet(frames, cuts):
    width, height = frames[cuts[0]].size
    gap, title = 8, 25
    board = Image.new("RGB", (3 * (width + gap) + gap, len(cuts) * (height + title) + gap),
                      "#141519")
    draw = ImageDraw.Draw(board)
    for row, k in enumerate(cuts):
        before, after = frames[k - 1], frames[k]
        overlay = Image.blend(before, after, .5)
        labels = (f"OUT   {k - 1}", "OVERLAY   50%", f"IN   {k}")
        y = row * (height + title)
        for col, image in enumerate((before, overlay, after)):
            x = gap + col * (gap + width)
            draw.text((x, y + 6), labels[col], fill="#E4E5EC")
            board.paste(image, (x, y + title))
    return board


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("cuts", type=int, metavar="FRAME", nargs="+")
    parser.add_argument("-o", "--output", type=Path, required=True, metavar="SHEET.png")
    args = parser.parse_args()
    cuts = sorted(set(args.cuts))
    if cuts[0] < 1:
        parser.error("Each incoming frame must have a preceding frame.")
    if args.output.suffix.lower() != ".png" or args.output.resolve() == args.video.resolve():
        parser.error("Provide a separate PNG output path.")
    numbers = sorted({n for k in cuts for n in (k - 1, k)})
    try:
        with tempfile.TemporaryDirectory() as tmp:
            frames = extract(args.video, numbers, Path(tmp))
        sheet(frames, cuts).save(args.output)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
