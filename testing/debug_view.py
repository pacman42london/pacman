from engine import World


def render(world: World) -> str:
    g = world.grid
    W, H = g.width, g.height
    rows: list[str] = []
    for y in range(H):
        top = "+"
        mid = ""
        for x in range(W):
            c = g.maze.cells[y][x]
            top += ("---" if c.north else "   ") + "+"
            left = "|" if c.west else " "
            if (x, y) == world.player.cell:
                ch = "P"
            elif any(gh.cell == (x, y) for gh in world.ghosts):
                ch = "G"
            elif g.is_sealed(x, y):
                ch = "#"
            elif (x, y) in world.super_pellets:
                ch = "O"
            elif (x, y) in world.pellets:
                ch = "."
            else:
                ch = " "
            mid += f"{left} {ch} "
        rows.append(top)
        rows.append(mid + "|")
    rows.append("+" + "---+" * W)
    return "\n".join(rows)
