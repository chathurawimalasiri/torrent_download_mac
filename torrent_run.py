# torrent_run.py
#
# Install aria2 first:
# Ubuntu / Google Colab: sudo apt-get install -y aria2
# macOS: brew install aria2
# Windows: winget install aria2.aria2
#
# Usage:
# python3 torrent_run.py --out_dir "/path/to/Downloads"
# Then this asks for link, if you do not have the link
# just enter then ask for .torrent file and 
# please give the .torrent file with the path
# Ex - XXXX/ffff/fv.torrent

import os
import argparse
import shutil
import subprocess


def download(source, out_dir):
    os.makedirs(out_dir, exist_ok=True)

    if not shutil.which("aria2c"):
        print("Error: Please install aria2 first.")
        return 1

    command = [
        "aria2c",
        f"--dir={out_dir}",
        "--continue=true",
        "--seed-time=0",
        "--max-tries=5",
        "--retry-wait=5",
        "--auto-file-renaming=false",
        "--allow-overwrite=false",
        "--summary-interval=1",
        "--console-log-level=warn",
        source,
    ]

    try:
        result = subprocess.run(command)

        if result.returncode == 0:
            print("\nDownload completed!")
            print("Saved to:", out_dir)
        else:
            print("\nDownload failed. Run again to resume.")

        return result.returncode

    except KeyboardInterrupt:
        print("\nDownload stopped. Run again to resume.")
        return 130


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out_dir", required=True)
    args = parser.parse_args()

    out_dir = os.path.abspath(os.path.expanduser(args.out_dir))

    link = input(
        "Enter magnet or download link (Enter to use .torrent file): "
    ).strip()

    if link:
        if not link.startswith(("magnet:?", "http://", "https://")):
            print("Invalid download link.")
            return 1

        source = link

    else:
        source = input("Enter .torrent file location: ").strip()
        source = source.strip('"').strip("'")
        source = os.path.abspath(os.path.expanduser(source))

        if not os.path.isfile(source):
            print("Torrent file not found:", source)
            return 1

        if not source.lower().endswith(".torrent"):
            print("Please provide a valid .torrent file.")
            return 1

    return download(source, out_dir)


if __name__ == "__main__":
    raise SystemExit(main())

