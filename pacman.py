from program_controller import ProgramController
import sys
from shared_utils import resource_path


def main() -> None:
    if len(sys.argv) == 2:
        config = sys.argv[1]
        print(f"Running in normal Python process with config file: {config}.")
    elif getattr(sys, "frozen", False) and hasattr(sys, '_MEIPASS'):
        config = resource_path("config.json")
        print("Running in Pyinstaller bundle with default config file: ",
              config)
    else:
        sys.exit("Run program using uv run python pacman.py <config.json>")
    pc = ProgramController(config)
    pc.program_loop()


if __name__ == "__main__":
    main()
