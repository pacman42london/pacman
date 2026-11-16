import json
from typing import Any
from pydantic import (BaseModel, Field, ConfigDict,
                      field_validator, ValidatorFunctionWrapHandler,
                      ValidationError)
from pydantic_core import PydanticUseDefault


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="ignore", frozen=True)


class Ghost(StrictModel):
    ghost_type: str = Field(default="basic")
    points_per_ghost: int = Field(default=150, gt=0)
    respawn_time: float = Field(default=15.0, ge=0)


class Level(StrictModel):
    level: int = Field(default=1, gt=0)
    width: int = Field(default=16, gt=5)
    height: int = Field(default=16, gt=5)
    points_per_pacgum: int = Field(default=1, gt=0)
    points_per_super_pacgum: int = Field(default=5, gt=0)
    ghosts: list[Ghost] = Field(
            default_factory=lambda: [
                Ghost(ghost_type="basic", points_per_ghost=150,
                      respawn_time=20.0)
                for _ in range(4)])

    @staticmethod
    def default_ghost() -> Ghost:
        return Ghost(ghost_type="basic", points_per_ghost=150,
                     respawn_time=20.0)

    @field_validator("ghosts", mode="before")
    def fix_invalid_ghosts(cls, v: Any) -> Any:
        if not isinstance(v, list):
            return v
        fixed = []
        for i, ghost in enumerate(v):
            try:
                fixed.append(Ghost.model_validate(ghost))
            except ValidationError:
                fixed.append(cls.default_ghost())
        return fixed

    @field_validator("*", mode='wrap')
    def default_if_invalid(cls,
                           v: int | list[Ghost],
                           handler: ValidatorFunctionWrapHandler
                           ) -> Any:
        try:
            return handler(v)
        except ValidationError:
            raise PydanticUseDefault() from None


class Config(StrictModel):
    levels: list[Level]
    lives: int = Field(default=3, gt=0)
    seed: int = Field(default=42)
    level_max_time: int = Field(default=90, gt=0)
    """
    @model_validator
    def validation_rules(self) -> BaseModel:
        if not self.contact_id.startswith("AC"):
            raise ValueError("contact_id must have prefix 'AC'")
        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError("Physical must be verified")
        if (self.contact_type == ContactType.telepathic
           and self.witness_count < 3):
            raise ValueError("Telepathic contact requires at least"
                             " 3 witnesses")
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError("Strong signals (> 7.0) should be backed up "
                             "with a received message")
        return self
    """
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
