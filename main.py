import parsing
import maze_manager


def main():
    config = parsing.parse_config("config.txt")
    print(f"\nConfig details: {config}")
    width = config["width"]
    height = config["height"]
    print(f"\nGrid size details / Width : {width}, Height: {height}\n")
    maze = maze_manager.Maze(config)
    maze.generate()
    if not config["perfect"]:
        maze.make_imperfect(0.90)
    maze.cell_hex(config["output_file"])
    maze.save(config["output_file"])
    maze.reset_visited()
    print(maze.solve_maze(config["entry"], config["exit"]))


if __name__ == "__main__":
    main()
