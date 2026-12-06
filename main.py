"""Publish the illustrated Saturday edition in the offline judge."""
from pathlib import Path
import os


def publish():
    directory = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    directory.mkdir(parents=True, exist_ok=True)
    artwork = Path(__file__).with_name('saturday.png')
    (directory / 'entry.png').write_bytes(artwork.read_bytes())


if __name__ == '__main__':
    publish()
