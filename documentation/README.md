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
- Deployment to a Itch.io.


# Instructions


# Configuration

Config format example here?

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

# General Software Architecture

A modular approach was taken to the program architecture. We had a main pacman.py script that creates a ProgramController instance and then runs ProgramController loop, which is responsible for running the entire game at a high level. Beneath this, there are then sub parts, generally structured in an MVC (Model View Controller) layout, with additional utils. The three main MVC sub modules are the game, the menus and the high scores. In each, the model is the engine, which is responsible for providing methods for changing states, the view is the renderer, responsible for displaying each screen, and the controller runs the sub module (calling the engine and renderer) and returns a ProgramState for the ProgramController to change to direct the program to another MVC if neeeded.

[More about MVC](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93controller)

This is a diagram we used when planning the software architecture:
![MVC structure of the project](resources/MVC.png)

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
| <a href="resources/MVC.png"><img alt="Model View Controller" src="resources/MVC.png" width="350"/></a> |

| Escalidraw Project Structure |
| :---: |
| <a href="resources/escalidraw_project_structure.png"><img alt="Escalidraw Project Structure" src="resources/escalidraw_project_structure.png" height="350"/></a> |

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
| <a href="resources/Backlog_view_w1.png"><img alt="Github projects backlog view" src="resources/Backlog_view_w1.png" width="350"/></a> | <a href="resources/Sprint_view_w1.png"><img alt="Github projects sprint view" src="resources/Sprint_view_w1.png" width="350"/></a> |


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
| <a href="resources/backlog_view_w2.png"><img alt="Github projects backlog view" src="resources/backlog_view_w2.png" width="350"/></a> | <a href="resources/Sprint_view_w2.png"><img alt="Github projects sprint view" src="resources/Sprint_view_w2.png" width="350"/></a> |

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
| <a href="resources/Backlog_view_w3.png"><img alt="Github projects backlog view" src="resources/Backlog_view_w3.png" width="350"/></a> | <a href="resources/sprint_view_w3.png"><img alt="Github projects sprint view" src="resources/sprint_view_w3.png" width="350"/></a> |


| Github Contribution Graph |
| :---: |
| <a href="resources/contribution_graph.png"><img alt="Final Contribution Graph" src="resources/contribution_graph.png" width="350"/></a> |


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
