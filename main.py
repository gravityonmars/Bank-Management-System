"""Development and PyInstaller launcher for the banking CLI."""

from pathlib import Path
import sys


# Make the src-layout package importable when this file is run directly from a
# source checkout. Installed users enter through the console script instead.
source_directory = Path(__file__).resolve().parent / "src"
if source_directory.is_dir():
    sys.path.insert(0, str(source_directory))

from bank_management_system.cli import main


if __name__ == "__main__":
    main()
