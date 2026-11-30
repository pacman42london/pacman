import json
from typing import Any
from pydantic import (BaseModel, Field, ConfigDict,
                      field_validator, ValidatorFunctionWrapHandler,
                      ValidationError, ValidationInfo)
from pydantic_core import PydanticUseDefault


class StrictModel(BaseModel):
    """Base for all config models.
    Unknown keys in the input are ignored and instances are immutable
    when created
    """
    model_config = ConfigDict(extra="ignore", frozen=True)


class Ghost(StrictModel):
    """Configuration of a single ghost."""
    points_per_ghost: int = Field(default=150, gt=0)
    respawn_time: float = Field(default=15.0, ge=0)
    move_interval: float = Field(default=0.75, gt=0)


class Level(StrictModel):
    """Configuration for a single level.

    Invalid values do not reject the level. Each invalid field falls
    back to its default, and each invalid ghost is replaced by a default
    ghost, with a message printe for every fix.
    """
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
        """Build the ghost used in place of an invalid one."""
        return Ghost(points_per_ghost=150,
                     respawn_time=5.0,
                     move_interval=0.75)

    @field_validator("ghosts", mode="before")
    def fix_invalid_ghosts(cls, v: Any, info: ValidationInfo) -> Any:
        """Validate ghosts one by one, replacing nvalid ones with a default
        Runs before the standard validation so that one bad ghost does
        not invalidate the whole list.

        ARGS:
            - v: raw value of the field.
            - info: Validation context, used to read the level number.
        RETURNS:
            The list with every invalid ghost repalced, or
            the raw value unchanged.
        """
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
        """Fall back to a field's default when its value is invalid.

        ARGS:
            - v: raw value of the field.
            - handler: Standard validation for the field.
            - info: Validation context, used to read the level number.
        RETURNS:
            The validated value.
        RAISES:
            PydanticUseDefault: If validation fails, telling pydantic
            to use the field's default instead.
        """
        try:
            return handler(v)
        except ValidationError:
            print(f"Invalid level {info.data.get("level", "?")}."
                  "Using default level.")
            raise PydanticUseDefault() from None


class Config(StrictModel):
    """Full game configuration.

    ATTRIBUTES:
        - levels: Levels of the game, in play order.
        - lives: Lives the player starts with.
        - seed: Seed for random generation.
        - level_max_time: Time limit of a level, in seconds.
    """
    levels: list[Level] = Field(default_factory=lambda: Config.default_level(), min_length=1)
    lives: int = Field(default=3, gt=0)
    seed: int = Field(default=42)
    level_max_time: int = Field(default=120, gt=0)

    @staticmethod
    def default_level() -> Level:
        """Build the ghost used in place of an invalid one."""
        return [Level(level=1,
                     width=16,
                     height=16,
                     points_per_pacgum=1,
                     points_per_super_pacgum=5,
                     ghosts=[Ghost(points_per_ghost=150,
                                  respawn_time=5.0,
                                  move_interval=0.75)
                             for _ in range(4)])]

    @field_validator("*", mode='wrap')
    def default_if_invalid(cls,
                           v: int | list[Ghost],
                           handler: ValidatorFunctionWrapHandler,
                           info: ValidationInfo
                           ) -> Any:
        """Fall back to a field's default when its value is invalid.

        Applied to every field of the config. Each error is printed
        with the name of the field.

        ARGS:
            - v: Raw value of the field.
            - handler: Standard validation for the field.
            - info: Validation context, used to read the field name.

        RETURNS:
            The validated value.

        RAISES:
            PydanticUseDefault: If validation fails, telling pydantic
                to use the field's default instead.
        """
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
        """Build the config used when the file is missing or unreadable.

        RETURNS:
            A config with a single 16x16 level and four default ghosts.
        """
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
    """Loads the game configuration from a JSON file"""
    def parse_config(self, filepath: str) -> Config:
        """Read, clean and validate a config file.
        ARGS:
            - filepath: Path to the JSON config file.
        RETURNS:
            The validated config, or the default config on failure.
        """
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
        """Turn parsed JSON data into validated config.
        ARGS:
            - config_dict: Config data as loaded from JSON.
        RETURNS:
            The validated config.
        """
        return Config.model_validate(config_dict)


if __name__ == "__main__":
    print(Parser().parse_config("config.json"))
