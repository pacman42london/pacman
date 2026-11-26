import json
from pydantic import BaseModel, ConfigDict, Field, ValidationError


class HiscoreEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1, max_length=5)
    score: int = Field(ge=0)


class HiscoresParser:

    def parse_hiscores_file(self, filepath: str) -> list[dict[str, str | int]]:
        """
        Parse, show error page if invalid json/format, no file
        OK to be empty []
        """
        hiscores: list[dict[str, str | int]] = []
        try:
            with open(filepath, "r") as f:
                lines = f.read().split("\n")
            no_comm = "\n".join(
                    line for line in lines
                    if not line.lstrip().startswith("#"))

            hiscores_list = json.loads(no_comm)
            hiscores = [HiscoreEntry.model_validate(entry).model_dump()
                        for entry in hiscores_list]

        except FileNotFoundError:
            print(f"{filepath} not found. Proceeding with empty high scores.")

        except json.JSONDecodeError:
            print("JSON file is incorrectly formatted."
                  " Proceeding with empty high scores.")

        except ValidationError as e:
            print("JSON high scores has incorrect keys or values.\n",
                  e,
                  "\nProceeding with empty high scores")

        return hiscores
