*This project has been created as part of the 42 curriculum by asmolna and jwheatin.*

# Description

The aim of the project was to create a playable Pac-Man game in Python, with modular components and simple graphical components (similar to MLX).

The project supports:
- Custom configuration via a JSON file to set game parameters.
- Robust error handling.
- Level generation from an external maze generator package.
- A persistent high scores system.
- A GUI with main menu, game view, game-over handling and high scores.
- A cheat mode.
- Deployment to a Itch.io.

# Instructions

# Resources



# Configuration

# High Scores

The high scores for the project are stored in the hiscores.json file, with name and score fields. The player name can be up to 5 characters, which have to be alphanumeric. For example:
```
[
    {
        "name": "play1",
        "score": 1000
    },
    {
        "name": "play2",
        "score": 20
    },
    {
        "name": "play3",
        "score": 1
    }
]
```

The file is parsed into the program using the HiscoresParser in preprocessors directory, using a Pydantic model to validate the fields. High scores, like other parts of the program follows an MVC strucure, with a controller, engine and renderer, as well as states within high scores.

Upon either game completion or game over, the user is prompted to enter their name to save their score to the high scores. Upon this happening, their score is added to the Python data and then hiscores.json is updated to include the new score. After entering their name and saving the high score, ths player is taken to the view high scores page. Viewing the high scores shows up to 10 entries per page, with the ability to move page down and up to view more scores. The player can then get back to the main menu by pressing ESC.

# Maze Generation

# Implementation

# General Software Architecture

# Project Management
