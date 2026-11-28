import json
from typing import Any
from pydantic import (BaseModel, Field, ConfigDict,
                      field_validator, ValidatorFunctionWrapHandler,
                      ValidationError, ValidationInfo)
from pydantic_core import PydanticUseDefault


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="ignore", frozen=True)


class Ghost(StrictModel):
    points_per_ghost: int = Field(default=150, gt=0)
    respawn_time: float = Field(default=15.0, ge=0)
    move_interval: float = Field(default=0.75, gt=0)


class Level(StrictModel):
    level: int = Field(default=1, gt=0)
    width: int = Field(default=16, gt=5)
    height: int = Field(default=16, gt=5)
    points_per_pacgum: int = Field(default=1, gt=0)
    points_per_super_pacgum: int = Field(default=5, gt=0)
    ghosts: list[Ghost] = Field(
            default_factory=lambda: [
                Ghost(points_per_ghost=150,
                      respawn_time=5.0,
                      move_interval=0.75)
                for _ in range(4)])

    @staticmethod
    def default_ghost() -> Ghost:
        return Ghost(points_per_ghost=150,
                     respawn_time=5.0,
                     move_interval=0.75)

    @field_validator("ghosts", mode="before")
    def fix_invalid_ghosts(cls, v: Any, info: ValidationInfo) -> Any:
        if not isinstance(v, list):
            return v
        fixed = []
        for i, ghost in enumerate(v):
            try:
                fixed.append(Ghost.model_validate(ghost))
            except ValidationError as e:
                for err in e.errors():
                    field = ".".join(str(p) for p in err["loc"])
                    print(f"Level {info.data.get("level", "?")}: "
                          f"ghosts[{i}].{field}: "
                          f"{err['msg']} (got {err['input']})."
                          f"\nUsing default ghost.")
                fixed.append(cls.default_ghost())
        return fixed

    @field_validator("*", mode='wrap')
    def default_if_invalid(cls,
                           v: int | list[Ghost],
                           handler: ValidatorFunctionWrapHandler,
                           info: ValidationInfo
                           ) -> Any:
        try:
            return handler(v)
        except ValidationError:
            print(f"Invalid level {info.data.get("level", "?")}."
                  "Using default level.")
            raise PydanticUseDefault() from None


class Config(StrictModel):
    levels: list[Level]
    lives: int = Field(default=3, gt=0)
    seed: int = Field(default=42)
    level_max_time: int = Field(default=120, gt=0)

    @field_validator("*", mode='wrap')
    def default_if_invalid(cls,
                           v: int | list[Ghost],
                           handler: ValidatorFunctionWrapHandler,
                           info: ValidationInfo
                           ) -> Any:
        try:
            return handler(v)
        except ValidationError as e:
            for err in e.errors():
                print(f"Config.{info.field_name} - "
                      f"{err['msg']} (got {err['input']})."
                      f"\nUsing default value.")
            raise PydanticUseDefault() from None

    @classmethod
    def default(cls) -> "Config":
        return cls(levels=[Level(
            level=1,
            width=16,
            height=16,
            points_per_pacgum=10,
            points_per_super_pacgum=50,
            ghosts=[Ghost(points_per_ghost=150,
                          respawn_time=5.0,
                          move_interval=0.75)] * 4,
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
