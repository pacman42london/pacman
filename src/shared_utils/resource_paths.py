import os
import sys


def resource_path(relative_path: str) -> str:
    base_path = getattr(sys, "_MEIPASS", os.getcwd())
    return os.path.join(base_path, relative_path)


def save_path(filepath: str) -> str:
    if getattr(sys, "_MEIPASS", False):
        return os.path.join(os.path.dirname(sys.executable), filepath)
    return os.path.join(os.getcwd(), filepath)
