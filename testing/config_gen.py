import json


def generate_levels_json(
    num_levels: int = 10,
    width: int = 14,
    height: int = 14,
    num_ghosts: int = 4,
    points_per_pacgum: int = 10,
    points_per_super_pacgum: int = 50,
    points_per_ghost: int = 200,
    start_respawn_time: float = 6.0,
    respawn_time_delta: float = -0.5,
    start_exposed_time: float = 6.0,
    exposed_time_delta: float = -0.5,
    start_move_interval: float = 0.75,
    move_interval_delta: float = -0.05,
) -> str:
    levels = []
    for i in range(num_levels):
        ghost_config = {
            "points_per_ghost": points_per_ghost,
            "respawn_time": max(
                1.0, round(start_respawn_time + i * respawn_time_delta, 2)),
            "exposed_time": max(
                0.5, round(start_exposed_time + i * exposed_time_delta, 2)),
            "move_interval": max(
                0.05, round(start_move_interval + i * move_interval_delta, 3)),
        }
        levels.append({
            "level": i + 1,
            "width": width,
            "height": height,
            "points_per_pacgum": points_per_pacgum,
            "points_per_super_pacgum": points_per_super_pacgum,
            "ghosts": [ghost_config.copy() for _ in range(num_ghosts)],
        })
    return json.dumps({"levels": levels}, indent=4)


with open("config.json", "w") as f:
    f.write(generate_levels_json())
