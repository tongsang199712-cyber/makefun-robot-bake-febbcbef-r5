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


def deliver_picture():
    source = locate_asset()
    if not os.path.isfile(source):
        raise SystemExit("bundled picture is missing: " + source)
    folder = choose_output_folder()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.png")
    shutil.copyfile(source, destination)
    return destination


def main():
    written = deliver_picture()
    size = os.path.getsize(written)
    sys.stdout.write("wrote %s (%d bytes)\n" % (written, size))


if __name__ == "__main__":
    main()
