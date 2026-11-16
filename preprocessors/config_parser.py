import json
from typing import Any
from pydantic import BaseModel, Field, ConfigDict


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="ignore", frozen=True)


class Ghost(StrictModel):
    ghost_type: str = Field(default="basic")
    points_per_ghost: int = Field(default=200, gt=0)
    respawn_time: float = Field(default=15.0, ge=0)


class Level(StrictModel):
    level: int = Field(default=1, gt=0)
    width: int = Field(default=16, gt=5)
    height: int = Field(default=16, gt=5)
    points_per_pacgum: int = Field(default=1, gt=0)
    points_per_super_pacgum: int = Field(default=5, gt=0)
    ghosts: list[Ghost] = Field(default=[Ghost(ghost_type="basic",
                                               points_per_ghost=200,
                                               respawn_time=20.0)] * 4)


class Config(StrictModel):
    levels: list[Level]
    lives: int = Field(default=3, gt=0)
    seed: int = Field(default=42)
    level_max_time: int = Field(default=90, gt=0)

    @classmethod
    def default(cls) -> "Config":
        return cls(levels=[Level(
            level=1,
            width=16,
            height=16,
            points_per_pacgum=10,
            points_per_super_pacgum=50,
            ghosts=[Ghost(ghost_type="basic",
                          points_per_ghost=200,
                          respawn_time=20.0)] * 4,
            )])


class Parser:
    def parse_config(self, filepath: str) -> Config:
        try:
            with open(filepath, "r") as f:
                lines = f.read().split("\n")
                no_comm = "\n".join(
                        line for line in lines
                        if not line.lstrip().startswith("#"))
            return self.validate_config(json.loads(no_comm))

        except FileNotFoundError:
            print(f"{filepath} not found. Proceeding with default config.")
            return Config.default()
        except json.JSONDecodeError:
            print("JSON file is incorrectly formatted."
                  " Proceeding with default config.")
            return Config.default()
        return Config()

    def validate_config(self, config_dict: dict[str, Any]) -> Config:
        return Config.model_validate(config_dict)


if __name__ == "__main__":
    print(Parser().parse_config("config.json"))
