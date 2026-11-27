from game.game_engine import (pinky_target, blinky_target,
                              inky_target, clyde_target)
from game import Direction


print(blinky_target((1, 1)))
print(pinky_target((1, 1), Direction.EAST))
print(inky_target((5, 5), Direction.EAST, (1, 1)))
print(clyde_target((1, 15), (4, 13), (0, 15)))
