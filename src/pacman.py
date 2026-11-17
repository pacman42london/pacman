from game import game_loop


"""
This will be where the main controller loop is.
Depending on the state, launch corresponding controller
"""


def main() -> None:
    game_loop("config.json")


if __name__ == "__main__":
    main()
