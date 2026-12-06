"""Publish the illustrated Saturday edition in the offline judge."""
from pathlib import Path
import os
import shutil


def publish():
    directory = Path(os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output')
    directory.mkdir(parents=True, exist_ok=True)
    artwork = Path(__file__).with_name('saturday.png')
    shutil.copyfile(artwork, directory / 'entry.png')


if __name__ == '__main__':
    publish()
