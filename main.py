# SPDX-License-Identifier: MIT
"""Entry program for the make.fun one-image robot-baker bounty.

The picture itself ships inside this repository as a bundled asset.
Running this program places that picture at the output location the
grader reads: entry.png inside MAKEFUN_OUTPUT_DIR when that variable
is set, otherwise inside /output.
"""

import os
import shutil
import sys


def locate_asset():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "assets", "entry.png")


def choose_output_folder():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def check_png(path):
    """Confirm the bundled asset really is a PNG before delivering it."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("bundled picture is not a PNG: " + path)
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width == 0 or height == 0:
        raise SystemExit("bundled picture has empty dimensions: " + path)
    return width, height


def deliver_picture():
    source = locate_asset()
    if not os.path.isfile(source):
        raise SystemExit("bundled picture is missing: " + source)
    check_png(source)
    folder = choose_output_folder()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.png")
    shutil.copyfile(source, destination)
    return destination


def main():
    written = deliver_picture()
    size = os.path.getsize(written)
    source_size = os.path.getsize(locate_asset())
    if size != source_size:
        raise SystemExit(
            "delivered picture size %d does not match bundled %d"
            % (size, source_size)
        )
    width, height = check_png(written)
    sys.stdout.write(
        "wrote %s (%d bytes, %dx%d)\n" % (written, size, width, height)
    )


if __name__ == "__main__":
    main()
