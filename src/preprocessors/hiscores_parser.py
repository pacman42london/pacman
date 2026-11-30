import json
from pydantic import BaseModel, ConfigDict, Field, ValidationError
from shared_utils import save_path


class HiscoreEntry(BaseModel):
    """
    Represents a validated high scores leaderboard entry.

    Atrributes:
        name: Player's name, between 1 and 10 chars.
        score: Player's score, greater than 0.
    """

    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1, max_length=5)
    score: int = Field(gt=0)


class HiscoresParser:
    """
    Responsible for parsing the hiscores json file into python format.
    """

    def parse_hiscores_file(self, hiscores_file: str
                            ) -> list[dict[str, str | int]]:
        """
        Parse hiscores file into python list of dicts (entries).

        Args:
            hiscores_file: Filepath to the high scores json file location.

        Returns:
            hiscores: List of dicts, each representing a high scores entry.
        """

        hiscores: list[dict[str, str | int]] = []
        try:
            with open(save_path(hiscores_file), "r") as f:
                lines = f.read().split("\n")
            no_comm = "\n".join(
                    line for line in lines
                    if not line.lstrip().startswith("#"))

            hiscores_list = json.loads(no_comm)
            hiscores = [HiscoreEntry.model_validate(entry).model_dump()
                        for entry in hiscores_list]

        except FileNotFoundError:
            print(f"{hiscores_file} not found. "
                  "Proceeding with empty high scores.")

        except json.JSONDecodeError:
            print("JSON file is incorrectly formatted."
                  " Proceeding with empty high scores.")

        except ValidationError as e:
            print("JSON high scores has incorrect keys or values.\n",
                  e,
                  "\nProceeding with empty high scores")

        return hiscores
