import json
from dataclasses import dataclass, field, fields
from typing import Any


@dataclass
class Config:

    levels: list[dict[str, int]] = field(default_factory=lambda: [
        {"width": 16, "height": 16},
        {"width": 12, "height": 12}
        ])
    lives: int = 3
    pacgum: int = 42
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_max_time: int = 90

    def __post_init__(self) -> None:
        self.validate_levels()
        self.validate_lives()
        # self.validate_pacgum()
        self.validate_points_per_pacgum()
        self.validate_points_per_super_pacgum()
        self.validate_points_per_ghost()
        self.validate_seed()
        self.validate_level_max_time()

    def validate_levels(self) -> None:
        if isinstance(self.levels, list) and len(self.levels) > 0:
            for level in self.levels:
                if (isinstance(level, dict) and len(level) == 2 and
                    isinstance(level.get("width", None), int)
                    and level["width"] >= 4 and
                    isinstance(level.get("height", None), int)
                        and level["height"] >= 4):
                    return
        print("Invalid levels field:",
              self.levels,
              "Setting to default.",
              sep="\n", end="\n\n")
        self.levels = [
            {"width": 16, "height": 16},
            {"width": 12, "height": 12}
            ]

    def validate_lives(self) -> None:
        if not isinstance(self.lives, int) or self.lives <= 0:
            print("Invalid lives field :",
                  self.lives,
                  "Setting to default value 3.",
                  sep="\n", end="\n\n")
            self.lives = 3

    def validate_points_per_pacgum(self) -> None:
        if (not isinstance(self.points_per_pacgum, int) or
                self.points_per_pacgum < 0):
            print("Invalid points per pacgum field :",
                  self.points_per_pacgum,
                  "Setting to default value 10.",
                  sep="\n", end="\n\n")
            self.points_per_pacgum = 10

    def validate_points_per_super_pacgum(self) -> None:
        if (not isinstance(self.points_per_super_pacgum, int) or
                self.points_per_super_pacgum < 0):
            print("Invalid points per super pacgum field:",
                  self.points_per_super_pacgum,
                  "\nSetting to default value 50.",
                  sep="\n", end="\n\n")
            self.points_per_super_pacgum = 50

    def validate_points_per_ghost(self) -> None:
        if (not isinstance(self.points_per_ghost, int)
                or self.points_per_ghost < 0):
            print("Invalid points per ghost field:",
                  self.points_per_ghost,
                  "Setting to default value 200.",
                  sep="\n", end="\n\n")
            self.points_per_ghost = 200

    def validate_seed(self) -> None:
        if not isinstance(self.seed, int) or self.seed < 0:
            print("Invalid seed field:",
                  self.seed,
                  "Setting to default value 42.",
                  sep="\n", end="\n\n")
            self.seed = 42

    def validate_level_max_time(self) -> None:
        if (not isinstance(self.level_max_time, int) or
                self.level_max_time <= 0):
            print("Invalid level max time field:",
                  self.level_max_time,
                  "Setting to default value 90.",
                  sep="\n", end="\n\n")
            self.level_max_time = 90


class Parser:

    def parse_config(self, filepath: str) -> Config:
        try:
            with open(filepath, "r") as f:
                text_string = f.read()
                lines = text_string.split(sep="\n")
                removed_comments_lines = list(filter(
                    lambda line: not line.lstrip().startswith("#"), lines))
                rejoined_lines = "\n".join(removed_comments_lines)
                config_dict = json.loads(rejoined_lines)
                return self.validate_config(config_dict)
        except FileNotFoundError:
            print(f"{filepath} not found. Proceeding with default config.")
            return Config()
        except json.decoder.JSONDecodeError:
            print("JSON file is incorrectly formatted."
                  " Proceeding with default config.")
            return Config()

    def validate_config(self, config_dict: dict[str, Any]) -> Config:
        valid_attributes = {f.name for f in fields(Config)}
        filtered_dict = {k: v for k, v in config_dict.items()
                         if k in valid_attributes}
        validated_config = Config(**filtered_dict)
        return validated_config


if __name__ == "__main__":
    print(Parser().parse_config("config.json"))
