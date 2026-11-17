from preprocessors import Parser
from game import build_world
# from .debug_view import render
# """
# from preprocessors import MazeGenerator, MazeAdapter, Parser
# from engine import GameState, build_world, handle_keystroke, Session, update
# from .debug_view import render
# grid = Grid(MazeAdapter().output_maze_walls(MazeGenerator(
#     size=(16, 12),
#     seed=42).maze))

# spawn = (7, 5)
# corners = [(0, 0), (15, 0), (0, 11), (15, 11)]
# world = World(
#     grid=grid,
#     player=Player(spawn, spawn, Direction.WEST, 0.25, 0.0),
#     ghosts=[Ghost(c, c, Direction.NORTH, 0.3, 0.0, home=c) for c in corners],
#     pacgums=set(),
#     super_pacgums=set(corners),
#     time_left=90.0,
# )
config = Parser().parse_config("config.json")
print(f"Config:\n{config}\n")
world2 = build_world(config, 1)
# print(render(world2))
print()
# print(world2)
# """
# world = build_world((16, 12), 42)
# print(render(world))
# session = Session(world, GameState.PLAYING, 0, 3, 1)
# print()
# print("\n1. Game state before keystroke", session.state)
# handle_keystroke(session, "K_SPACE")
# print("\n2. Game state after keystroke", session.state)
# handle_keystroke(session, "K_SPACE")
# print("\n3. Game state after a second keystroke", session.state)

# handle_keystroke(session, "K_ESCAPE")
# print("\n3. Game state after pressing ESC", session.state)
# print()
# """
# session = Session(world2, GameState.PLAYING, 0, 3, 1)
# handle_keystroke(session, "K_DOWN")
# handle_keystroke(session, "K_RIGHT")
# handle_keystroke(session, "K_UP")
# print("handle_kestroke(sesh, 'K_LEFT'):")
# handle_keystroke(session, "K_LEFT")
# print()
# """

# session = Session(build_world((16, 12), 42), GameState.PLAYING)
# player = session.world.player
# print("start:", player.cell, player.direction.name)

# handle_keystroke(session, "K_UP")
# update(session, 0.25)
# print("step 1:", player.prev_cell, "->", player.cell, player.direction.name)

# handle_keystroke(session, "K_UP")
# update(session, 0.25)
# print("step 2:", player.prev_cell, "->", player.cell, player.direction.name)

# handle_keystroke(session, "K_UP")
# update(session, 0.25)
# print("step 3:", player.prev_cell, "->", player.cell, player.direction.name)

# handle_keystroke(session, "K_UP")
# update(session, 0.25)
# print("step 4:", player.prev_cell, "->", player.cell, player.direction.name)

# print(render(session.world))
