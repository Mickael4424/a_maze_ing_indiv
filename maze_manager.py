import random
from collections import deque


class Maze:
    def __init__(self, config):
        self.width = config["width"]
        self.height = config["height"]
        self.entry = config["entry"]
        self.exit = config["exit"]
        self.grid = self.create_grid()

    def create_cell(self):
        return {
            "N": True,
            "E": True,
            "S": True,
            "W": True,
            "visited": False
        }

    def create_grid(self):
        return [
            [self.create_cell() for _ in range(self.width)]
            for _ in range(self.height)
            ]

    def get_neighbors(self, x, y):
        neighbors = []
        if y > 0:
            neighbors.append((x, y - 1))
        if x < self.width - 1:
            neighbors.append((x + 1, y))
        if y < self.height - 1:
            neighbors.append((x, y + 1))
        if x > 0:
            neighbors.append((x - 1, y))
        return neighbors

    def get_unvisited_neighbors(self, x, y):
        return [
            (nx, ny)
            for nx, ny in self.get_neighbors(x, y)
            if not self.grid[ny][nx]["visited"]
        ]

    def remove_wall(self, x1, y1, x2, y2):
        dx = x2 - x1
        dy = y2 - y1
        if dx == 1:
            self.grid[y1][x1]["E"] = False
            self.grid[y2][x2]["W"] = False
        elif dx == -1:
            self.grid[y1][x1]["W"] = False
            self.grid[y2][x2]["E"] = False
        elif dy == 1:
            self.grid[y1][x1]["S"] = False
            self.grid[y2][x2]["N"] = False
        elif dy == -1:
            self.grid[y1][x1]["N"] = False
            self.grid[y2][x2]["S"] = False

    def generate(self):
        stack = []
        x, y = 0, 0
        self.grid[y][x]["visited"] = True
        while True:
            neighbors = self.get_unvisited_neighbors(x, y)
            if neighbors:
                nx, ny = random.choice(neighbors)
                self.remove_wall(x, y, nx, ny)
                stack.append((x, y))
                x, y = nx, ny
                self.grid[y][x]["visited"] = True
            elif stack:
                x, y = stack.pop()
            else:
                break

    def save(self, filename):
        with open(filename, "a") as f:
            for y in range(self.height):
                line_top = ""
                for x in range(self.width):
                    if self.grid[y][x]["N"]:
                        line_top += "+---"
                    else:
                        line_top += "+   "
                line_top += "+"
                f.write(line_top + "\n")

                line_mid = ""
                for x in range(self.width):
                    if self.grid[y][x]["W"]:
                        line_mid += "|"
                    else:
                        line_mid += " "
                    if (x, y) == self.entry and (x, y) == self.exit:
                        line_mid += "B"
                    elif (x, y) == self.entry:
                        line_mid += " E "
                    elif (x, y) == self.exit:
                        line_mid += " X "
                    else:
                        line_mid += "   "
                if self.grid[y][self.width - 1]["E"]:
                    line_mid += "|"
                f.write(line_mid + "\n")
            line_bottom = ""
            for x in range(self.width):
                if self.grid[self.height - 1][x]["S"]:
                    line_bottom += "+---"
                else:
                    line_bottom += "+   "
            line_bottom += "+"
            f.write(line_bottom + "\n")

    def reset_visited(self):
        for row in self.grid:
            for cell in row:
                cell["visited"] = False

    def make_imperfect(self, probability=0.1):
        for y in range(self.height):
            for x in range(self.width):
                if x < self.width - 1 and random.random() < probability:
                    if self.grid[y][x]["E"]:
                        self.remove_wall(x, y, x + 1, y)
                if y < self.height - 1 and random.random() < probability:
                    if self.grid[y][x]["S"]:
                        self.remove_wall(x, y, x, y + 1)

    def cell_hex(self, filename):
        with open(filename, "w") as f:
            for y in range(self.height):
                for x in range(self.width):
                    value = 0
                    if self.grid[y][x]["N"]:
                        value |= 1
                    if self.grid[y][x]["E"]:
                        value |= 2
                    if self.grid[y][x]["S"]:
                        value |= 4
                    if self.grid[y][x]["W"]:
                        value |= 8
                    value = hex(value)[2:].upper()
                    f.write(value)
                f.write("\n")
            x, y = self.entry
            str_entry = f"\n{x}, {y}"
            f.write(str_entry)
            x, y = self.exit
            str_exit = f"\n{x}, {y}\n\n"
            f.write(str_exit)

    def solve_maze(self, start, end):
        queue = deque([(start, "")])
        visited = set([start])
        directions = {
            "N": (0, -1),
            "E": (1, 0),
            "S": (0, 1),
            "W": (-1, 0)
        }
        while queue:
            (x, y), path = queue.popleft()
            if (x, y) == end:
                return path
            for d, (dx, dy) in directions.items():
                if not self.grid[y][x][d]:
                    nx, ny = x + dx, y + dy
                    if (nx, ny) not in visited:
                        visited.add((nx, ny))
                        queue.append(((nx, ny), path + d))
        return None
