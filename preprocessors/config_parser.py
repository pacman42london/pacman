import json
from dataclasses import dataclass


@dataclass
class Config:

    levels: list[dict[str, int]]
    lives: int = 3
    pacgum: int = 42
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_max_time: int = 90

    def validate_all_fields(self) -> None:
        # self.validate_levels()
        # self.validate_lives()
        # self.validate_pacgum()
        # self.validate_points_per_pacgum()
        # self.validate_points_per_super_pacgum()
        # self.validate_points_per_ghost()
        # self.validate_seed()
        # self.validate_level_max_time()
        pass

    def validate_levels(self) -> None:
        pass

    def validate_lives(self) -> None:
        if not isinstance(self.lives, int) or self.lives <= 0:
            print("Invalid lives field. Setting to default 3.")
            self.lives = 3


class Parser:

    def parse_config(self, filepath: str) -> dict:
        try:
            with open(filepath, "r") as f:
                config_dict = json.load(f)
                return self.validate_config(config_dict)
        except FileNotFoundError:
            print(f"{filepath} not found. Proceeding with default config.")
            return {}
        except json.decoder.JSONDecodeError:
            print("JSON file is incorrectly formatted."
                  " Proceeding with default config.")
            return {}

    def validate_config(self, config_dict: dict) -> dict:
        return {}


if __name__ == "__main__":
    print(Parser().parse_config("config.json"))
