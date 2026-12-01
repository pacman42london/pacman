_This project has been created as part of the 42 curriculum by asmolna and jwheatin._

## Table of Contents

1. [Description](#Description)
2. [Instructions](#Instructions)
3. [Configuration](#Configuration)
4. [High Scores](#High-Scores)
5. [Maze Generation](#Maze-Generation)
6. [Implementation](#Implementation)
7. [General Software Architecture](#General-Software-Architecture)
8. [Project Management](#Project-Management)
9. [Resources](#Resources)

  <br>

# Description

The aim of the project was to create a playable Pac-Man game in Python, with modular components and simple graphical components (similar to MLX).

**The project supports:**

- Custom configuration via a JSON file to set game parameters.
- Robust error handling.
- Level generation from an external maze generator package.
- A persistent high scores system.
- A GUI with main menu, game view, game-over handling and high scores.
- A cheat mode.
- Deployment to Itch.io.


# Instructions

## Makefile Commands

A mazegenerator zip file needs to be used in order to successfully generate the maze. The zip file supplied is *mazegenerator-00001.zip* and this is the file name allowed for in the Makefile, so if a differently named one is used, the MAZE_ZIP in the Makefile needs to be changed accordingly.

After ensuring this is present, the program can be run immediately using:
```
make run
```
This resolves and installs all necessary dependencies, including unzipping and installing the mazegenerator package using uv and then runs the game inside a uv virtual environment. The *pyproject.toml* files provides the dependencies list. This command uses `uv run python config.json` by default, but another config file can be supplied according to the structure in the config section and changed in the Makefile as needed.

`make clean` can be used to clean files created during install and running. `make fclean` is the same plus the virtual environment, so that a clean reinstall can be carried out after.

`make package` is suitable for use on a Linux OS creates a single executable file that is bundled with the provided `config.json`. It also creates a zipfile that can be uploaded to itch.io.

Other make rules include `install`, `debug`, `lint`, `lint-strict`.

## Start-up Screen and Main Menu

Upon game start-up, a title screen appears with a prompt to press space to continue.

After this, the player is taken to a main menu screen with play, settings, high scores and quit options. All menus in the game can be navigated using arrow keys and enter to select option.

Settings leads to options to change the colour theme of the game and start the game in cheat mode, where Pac-Man is invincible, can move through walls, and levels can be skipped using the `N` key.

### Playing the Game

The player controls Pac-Man, who can be controlled using the arrow keys or WASD to move. The rules of the game are the same as the original Pac-Man:
- Eat all pacgums in a level before the time runs out and you run out of lives.
- Don't get caught by the ghosts.
- You can eat the ghosts for a short period after eating one of the super pacgums in the corners of the maze.

The `ESC` key can be used to access the pause menu, `h` to pause and show in-game controls, `SPACE` to pause the game and `TAB` to toggle animations on and off.

### High Scores

Upon running out of time, losing all of your lives or completing all of the levels (10 by default), you can enter a name for your to be saved in the high scores. Names can be up to 5 alphanumeric characters (short like traditional arcade names). You can then view the high scores to see where you rank! You can't enter a high score on cheat mode.

# Configuration

The game is configured with a JSON file, `config.json`, at the root of the repository. Lines starting with `#` are treated as comments and removed before the file is parsed, so the config can be annotated.

The file is read by `Parser` in `src/preprocessors/config_parser.py` and validated with three nested Pydantic models: `Config` holds the global settings and a list of `Level`, and each `Level` holds a list of four `Ghost`.

**Structure**

```
{
    "lives": 3,
    "seed": 42,
    "level_max_time": 120,
    "levels": [
        {
            "level": 1,
            "width": 14,
            "height": 14,
            "points_per_pacgum": 10,
            "points_per_super_pacgum": 50,
            "ghosts": [
                {"points_per_ghost": 200, "respawn_time": 6.0, "move_interval": 0.75},
                {"points_per_ghost": 200, "respawn_time": 6.0, "move_interval": 0.75},
                {"points_per_ghost": 200, "respawn_time": 6.0, "move_interval": 0.75},
                {"points_per_ghost": 200, "respawn_time": 6.0, "move_interval": 0.75}
            ]
        }
    ]
}
```

The `config.json` we ship has 10 levels, all 14x14. The difficulty comes from the ghosts: `move_interval` drops from 0.75 to 0.3 seconds per cell and `respawn_time` from 6.0 to 1.5 seconds between level 1 and level 10.

**Faulty config handling**

A bad config never stops the game. Every problem is printed to the terminal and replaced with a safe value:

- **File missing or not valid JSON:** the whole built-in config is used: one 16x16 level, 10 points per pacgum, 50 per super-pacgum, four ghosts (150 points, 5.0 s respawn, 0.75 s move interval), 3 lives, seed 42 and 120 seconds per level.
- **Invalid or missing global key:** only that key falls back to its default, and the message names the key and the value it got.
- **Invalid or missing level key:** only that key falls back to its default. The rest of the level is kept.
- **Invalid ghost:** ghosts are validated one by one, so one bad ghost is replaced by a default ghost (150 points, 5.0 s respawn, 0.75 s move interval) without touching the other three. If the list does not have exactly four ghosts, four default ghosts are used.
- **Unknown keys** are ignored.
- **Level number not in the file:** the last level in the list is used.

The config models are frozen, so nothing can change the settings once the file is loaded.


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

The mazegenerator package provided is used to generate the maze for the program. This is initially installed as a package inside the virtual environment managed by uv. The MazeGenerator class is imported into the game engine and provides the generate method which is used to generate an imperfect maze (pefect=False by default). Braiding is used within MazeGenerator to create an imperfect maze suitable for Pac-Man.

The MazeAdapter class created for this project checks the output of maze adapter and converts it to a format more suitable for the rest of the code, whereby the walls are represented by cardinal directions in Cell class, with cardinal directions being bools. The Maze class in this project contains a 2D array of Cells which represents all of the maze walls in an xy-coordinate system.

# Implementation

The game is written in Python 3.12 with pygame for the window, drawing and keyboard, and Pydantic for validating the config and high scores files. Dependencies are managed with uv.

**State machines**

The program is driven by three enums. `ProgramState` decides which screen is running (title screen, main menu, settings, game, high scores). `GameState` covers one playthrough (playing, cheat mode, paused, legend, pause menu, level complete, game over). `HiscoresState` covers name entry, the leaderboard and the confirm screen. Each controller runs its own loop and returns the next `ProgramState`, so `ProgramController` only has to dispatch.

**Game data**

All game data lives in plain dataclasses in `game_utils.py`, and the engine is a set of functions that modify them. `World` is one level in progress: the grid, the player, the ghosts, the remaining pacgums and the timer. `Session` is the whole playthrough: the current `World`, plus score, lives and state, which carry over between levels. `Grid` wraps the adapted maze and answers the only question movement needs: can a character leave this cell in this direction?

**Building a level**

`build_world` generates the maze, then places everything from the layout itself:

- The player spawns on the open cell closest to the centre.
- The four ghosts start in the corners, and each corner also holds a super-pacgum. If a corner is closed off, the nearest open cell is used.
- Every other open cell gets a pacgum.
- Cells that are walled on all four sides (the "42" pattern from the generator) are skipped and drawn as solid blocks.

**Time and movement**

Characters move one cell at a time, but on their own clocks. The game loop runs at 60 FPS, measures `dt` once per frame and passes it to `update(session, dt)`. Each character has a `move_interval` (seconds per cell) and an accumulator: `dt` is added to it every frame, and each time it passes the interval the character steps one cell. This gives every ghost its own speed from the config, while the player is fixed at 0.25 seconds per cell. `dt` is capped at 0.1 seconds so a stalled frame cannot make anyone jump several cells.

The engine only knows whole cells. The renderer makes movement smooth by drawing each character between its previous cell and its current one, using how far the accumulator is through the interval.

**Input**

A key press sets the player's wanted direction, which is applied on the next step if there is no wall in the way. Held keys are also read every frame, so holding a direction keeps Pac-Man moving, and if two directions are held at once the last wanted direction wins. Space pauses, H opens the legend, Esc opens the pause menu and Tab switches the countdown animation on or off.

**Ghost behaviour**

Each ghost has a personality that picks a target cell, based on the original game:

| Ghost | Target |
| :--- | :--- |
| Blinky | Pac-Man's cell |
| Pinky | 4 cells in front of Pac-Man |
| Inky | Halfway between Blinky and the cell 2 in front of Pac-Man |
| Clyde | Pac-Man when further than 8 cells away, otherwise his own corner |

On every step a ghost looks at the directions it can move in, drops the one that would reverse it (unless it is in a dead end), and takes the one that ends closest to its target in a straight line. There is no pathfinding, which keeps the ghosts cheap to run and beatable.

Eating a super-pacgum makes every ghost edible for 5 seconds. They slow down, reverse on their first step, and after that refuse any move that takes them along a straight line towards Pac-Man. They flash during the last 3 seconds. An eaten ghost goes back to its corner, waits for its `respawn_time` and fades back in.

**Collisions and scoring**

Collisions are checked after every player step and every ghost step. A ghost touches Pac-Man if they share a cell, or if they swapped cells during the last step, which catches the case where they pass through each other. Touching an edible ghost scores its points. Touching any other ghost costs a life and sends everyone back to their starting cells.

Points are collected per level and added to the total when the level is completed, the timer runs out or the last life is lost. A level is complete when no pacgum or super-pacgum is left.

**Cheat mode**

Cheat mode is started from the Settings menu. Ghosts cannot hurt the player, the player can walk through walls, and N skips the current level. Scores from cheat mode are not saved to the high scores.

**Rendering**

Everything is drawn with pygame shapes (rectangles, circles and polygons) and one bundled font, so there are no image assets. Sizes are calculated from the maze dimensions when a level starts, so any maze size fits the 1280x720 window. Ghost sprites are drawn once per level onto their own surfaces and then blitted every frame. Colours, fonts and sizes sit in one frozen `DisplayOptions` dataclass, and the three themes (dark, light and greyscale) are three instances of it.

**Menus**

The main, settings, theme and pause menus all use one generic `MenuLoop`. It is given a dictionary that maps each menu option to the value to return, so a new menu is a new enum and a new dictionary.

**Code quality**

flake8 and mypy run on every commit through pre-commit, and on every pull request through GitHub Actions. The `testing/` directory has pytest tests for the config parser, the high scores and the game engine, which run without opening a window.

# General Software Architecture

A modular approach was taken to the program architecture. We had a main pacman.py script that creates a ProgramController instance and then runs ProgramController loop, which is responsible for running the entire game at a high level. Beneath this, there are then sub parts, generally structured in an MVC (Model View Controller) layout, with additional utils. The three main MVC sub modules are the game, the menus and the high scores. In each, the model is the engine, which is responsible for providing methods for changing states, the view is the renderer, responsible for displaying each screen, and the controller runs the sub module (calling the engine and renderer) and returns a ProgramState for the ProgramController to change to direct the program to another MVC if neeeded.

[More about MVC](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93controller)

This is a diagram we used when planning the software architecture:
![MVC structure of the project](documentation/MVC.png)

# Project Management

<details>
<summary id="planning"><h2 style="display: inline-block">  Planning</h2></summary>
<br>

Early on, we decided to approach this project with an Agile philosophy, so we broke the development cycle into five stages: planning, Sprint 1, Sprint 2, Sprint 3 and a final review.


**Tools**

- **GitHub Projects** - timeline with deadlines, and the issues needed for each stage, each with an assignee.
- **GitHub Actions** - runs mypy and linting on every pull request, so the `main` branch stays clean.
- **GitHub Flow** - `main` is kept clean, and each task lives in its own branch, which ensured frequent code reviews.
- **Escalidraw** - flow visualisation.


**Roles**

The roles were split into frontend (Jack) and backend (Ola). However, since Agile promotes a culture of responsiveness, each of us also worked on parts that were not directly assigned to us but needed attention at the time.

During planning we designed the data structures needed for both sides of the development, and agreed that Sprint 1 should end with an MVP (minimum viable product).


<br>

| Model View Controller |
| :---: |
| <a href="documentation/MVC.png"><img alt="Model View Controller" src="documentation/MVC.png" width="350"/></a> |

| Escalidraw Project Structure |
| :---: |
| <a href="documentation/escalidraw_project_structure.png"><img alt="Escalidraw Project Structure" src="documentation/escalidraw_project_structure.png" height="350"/></a> |

<br>

******************

</details>


<br>
<details>
<summary id="sprint_1"><h2 style="display: inline-block">     Sprint 1 - MVP</h2></summary>


**Overview:** a simple, walkable game.

**Highlights**

- Fully rendered maze with a pattern, ghosts, pacgums, Pac-Man and a stats HUD
- Simple keyboard controls
- Ghost movement
- Pacgum and super-pacgum consumption
- Game over on timeout

**Challenges**

A structure that grew faster than we planned it. We split the work early, with Jack on the renderer and Ola on the engine, and both started coding in parallel as soon as the maze adapter existed. That got us moving quickly, but the repo had no agreed shape. Files landed wherever was convenient, responsibilities overlapped, and our commits started conflicting.

Rather than patch it, we each built a restructuring proposal on a separate branch and compared them in code review. We kept Jack's skeleton (src/ layout, one-way dependencies, the `ProgramState`/`GameState` split) and combined it with Ola's per-screen pattern of state, engine, renderer and loop. Since we already had a natural engine/renderer division, the result is close to MVC: state is the model, the renderer is the view, and the engine and loop act as the controller. We ported the pieces over in small PRs instead of one big merge, because the file renames would have made that merge unmanageable.

<br>


| Github projects backlog | Github projects sprint |
| :---: | :---: |
| <a href="documentation/Backlog_view_w1.png"><img alt="Github projects backlog view" src="documentation/Backlog_view_w1.png" width="350"/></a> | <a href="documentation/Sprint_view_w1.png"><img alt="Github projects sprint view" src="documentation/Sprint_view_w1.png" width="350"/></a> |


<br>

******************

</details>


<br>
<details>
<summary id="sprint_2"><h2 style="display: inline-block">  Sprint 2 - architecture and game flow</h2></summary>
<br>


**Overview:** early in this sprint we decided the architecture should be
inspired by MVC (Model–View–Controller).


**Highlights**

- One-day challenge: each of us restructured the project to follow MVC in a separate branch. Jack's proposal was adopted, combined with Ola's internal design.
- High Scores view and menu rendering
- Multiple levels
- High Scores test suite (Jack)
- Animations: countdown, game over, level complete


**Challenges**

Two clocks, one game. Once the game was playable, we saw stuttering movement, ghosts that teleported or waited at cell edges, and a pause that didn't really freeze anything. We first treated these as separate bugs, but they had one cause: the engine and the renderer were each keeping their own time. The engine stepped on wall-clock time, while the pygame side ran its own render tick, so the animation progress drifted ahead of the real game step and snapped back.

We fixed it by giving the game a single source of time. The game loop owns one pygame clock, measures dt once per frame, and passes it into the engine's update(session, dt). The engine no longer reads the time itself, and every timer counts down in dt. Movement became smooth, per-ghost speeds work, and pause stops everything.

<br>


| Github projects backlog | Github projects sprint |
| :---: | :---: |
| <a href="documentation/backlog_view_w2.png"><img alt="Github projects backlog view" src="documentation/backlog_view_w2.png" width="350"/></a> | <a href="documentation/Sprint_view_w2.png"><img alt="Github projects sprint view" src="documentation/Sprint_view_w2.png" width="350"/></a> |

<br>

******************

</details>


<br>
<details>
<summary id="sprint_3"><h2 style="display: inline-block">Sprint 3 - features and polish</h2></summary>
<br>



**Overview:** with the core game complete, this sprint shifted from building to refining. We extended the gameplay with bonus features, the focused on making the codebase reliable and easy to maintain.


**Highlights**

- Cheat mode
- Extended keyboard controls: pause the game, skip animations
- Varied ghost behaviour
- High scores enhancement
- Testing


**Challenges**

Local testing wasn't enough. Up to this point each of us tested our own half locally: a playground script, sequential "brute force" tests alternating key presses and updates, and an ASCII debug view of the game state. That caught the bugs we could predict. The ones that cost us time only appeared when the two halves met: a prev_cell update in the wrong order that silently broke interpolation, a config.json path that resolved from the wrong folder and loaded old settings, and stray files shadowing real modules.

A game has too many small interacting details for ad-hoc checks, so we needed real test infrastructure: a pytest suite that runs the engine without a window, headless pygame for loop and menu tests, and the suite running alongside our lint checks.

<br>


| Github projects backlog | Github projects sprint |
| :---: | :---: |
| <a href="documentation/Backlog_view_w3.png"><img alt="Github projects backlog view" src="documentation/Backlog_view_w3.png" width="350"/></a> | <a href="documentation/sprint_view_w3.png"><img alt="Github projects sprint view" src="documentation/sprint_view_w3.png" width="350"/></a> |


| Github Contribution Graph |
| :---: |
| <a href="documentation/contribution_graph.png"><img alt="Final Contribution Graph" src="documentation/contribution_graph.png" width="350"/></a> |


<br>

******************

</details>


# Resources

- [Agile methodology](https://www.atlassian.com/agile)
- [MVC architecture](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93controller)
- [Package discovery](https://setuptools.pypa.io/en/latest/userguide/package_discovery.html)
- [mypy configuration](https://mypy.readthedocs.io/en/stable/config_file.html)
- [Pygame documentation](https://www.pygame.org/docs/ref/pygame.html)
- [Ghost behaviour and game mechanics](https://pacman.fandom.com/wiki)
- [Pydantic Validators](https://pydantic.dev/docs/validation/dev/concepts/validators/)
- [Pytest Docs](https://docs.pytest.org/en/stable/how-to/fixtures.html)

<br>

🏃‍♂️ [Jump back to the Table of Contents](#Table-of-Contents)

<br>
