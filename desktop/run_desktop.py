"""Entry point of the packaged desktop application (PyInstaller)."""
import sys

from bi_desktop.main import main

if __name__ == "__main__":
    sys.exit(main())
