# from preprocessors import MazeGenerator, MazeAdapter
from engine import GameState, build_world, handle_keystroke, Session, update
from frontend import DisplayManager

"""
Run with uv run python -m testing.playground_with_renderer
"""
"""
session = Session(world2, GameState.PLAYING, 0, 3, 1)
handle_keystroke(session, "K_DOWN")
handle_keystroke(session, "K_RIGHT")
handle_keystroke(session, "K_UP")
print("handle_kestroke(sesh, 'K_LEFT'):")
handle_keystroke(session, "K_LEFT")
print()
"""
dm = DisplayManager()

session = Session(build_world((16, 12), 42), GameState.PLAYING)
player = session.world.player

dm.render(session, "menu", "hiscores")

while True:
    handle_keystroke(session)
    update(session, 0.25)
    dm.render(session, "menu", "hiscores")
