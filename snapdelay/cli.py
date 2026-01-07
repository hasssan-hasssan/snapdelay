import argparse
import time
import os
import sys
import platform
from datetime import datetime
from ._version import __version__


def get_default_screenshot_dir() -> str:
    """
    Returns the default screenshot directory based on the operating system:
      - Windows: ~/Pictures/ScreenShots
      - macOS: ~/Desktop
      - Linux: ~/Pictures
    """
    system = platform.system()

    home = os.path.expanduser("~")

    if system == "Windows":
        return os.path.join(home, "Pictures", "ScreenShots")
    elif system == "Darwin":  # macOS
        return os.path.join(home, "Desktop")
    elif system == "Linux":
        # Try to respect XDG user dirs if available
        xdg_pictures_dir = os.environ.get("XDG_PICTURES_DIR")
        if xdg_pictures_dir:
            return xdg_pictures_dir
        else:
            return os.path.join(home, "Pictures")
    else:
        # Fallback for unknown systems
        return home


default_output_dir: str = get_default_screenshot_dir()


def take_screenshot(delay: int = 5, output_dir: str = default_output_dir) -> str:
    """Take a screenshot after a given delay and save it with a timestamped filename."""
    # Import PIL only when the function is called
    try:
        from PIL import ImageGrab
    except ImportError:
        raise ImportError("Please install Pillow: `pip install Pillow`")

    print(f"Taking screenshot in {delay} seconds...")
    time.sleep(delay)

    # Capture screenshot
    screenshot = ImageGrab.grab()

    # Generate filename
    timestamp = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
    filename = f"{timestamp}-screenshot.png"
    filepath = os.path.join(output_dir, filename)

    # Save
    screenshot.save(filepath)
    print(f"Screenshot saved: {filepath}")
    return filepath


def main():
    parser = argparse.ArgumentParser(description="Take a screenshot after a delay.")
    parser.add_argument(
        "--delay",
        type=int,
        default=5,
        help="Delay in seconds before taking the screenshot (default: 5)",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default=default_output_dir,
        help="Directory to save the screenshot (default: current directory)",
    )

    parser.add_argument("--version", help="Display version of current package.")
    args = parser.parse_args()

    if args.version:
        print(f"Snapdelay v{__version__}")
        sys.exit(0)

    take_screenshot(delay=args.delay, output_dir=args.output_dir)


if __name__ == "__main__":
    main()
