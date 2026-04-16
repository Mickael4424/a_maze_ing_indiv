import os


valid_keys = {
            "WIDTH",
            "HEIGHT",
            "ENTRY",
            "EXIT",
            "OUTPUT_FILE",
            "PERFECT"
}


def parse_config(file_name: str) -> dict:
    if not os.path.exists(file_name):
        raise FileNotFoundError(f"Parsing: File not found - {file_name}.")

    config = {}

    with open(file_name, "r") as f:
        lines = f.readlines()

    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.count("=") != 1:
            raise ValueError("Parsing: Invalid format (KEY=VALUE)")
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()

        if key not in valid_keys:
            raise ValueError(f"Parsing: Key not recognised - {key}")

        if key == "WIDTH":
            config["width"] = parse_positive_int(value, "WIDTH")

        elif key == "HEIGHT":
            config["height"] = parse_positive_int(value, "HEIGHT")

        elif key == "ENTRY":
            config["entry"] = parse_coord(value, "ENTRY")

        elif key == "EXIT":
            config["exit"] = parse_coord(value, "EXIT")

        elif key == "OUTPUT_FILE":
            if not value:
                raise ValueError("OUTPUT_FILE empty")
            config["output_file"] = value

        elif key == "PERFECT":
            config["perfect"] = parse_bool(value, "PERFECT")

    required = ["width", "height", "entry", "exit", "output_file", "perfect"]
    missing_keys = set(required) - set(config.keys())
    if missing_keys:
        raise ValueError(f"Parsing: missing keys - {missing_keys}")
    if config["height"] < 2 or config["width"] < 2:
        raise ValueError("Maze too small")
    for name in ["entry", "exit"]:
        x, y = config[name]
        if not (0 <= x < config["width"] and 0 <= y < config["height"]):
            raise ValueError(f"{name.upper()} outside limits")
    return config


def parse_positive_int(value: str, name: str) -> int:
    try:
        v = int(value)
    except ValueError:
        raise ValueError(f"{name} must be an integer")
    if v <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return v


def parse_coord(value: str, name: str) -> tuple[int, int]:
    try:
        x_str, y_str = value.split(",")
        x, y = int(x_str), int(y_str)
    except Exception:
        raise ValueError(f"{name} must be this format x,y")
    if x < 0 or y < 0:
        raise ValueError(f"{name} must have positive values")
    return x, y


def parse_bool(value: str, name: str) -> bool:
    if value.lower() == "true":
        return True
    elif value.lower() == "false":
        return False
    else:
        raise ValueError(f"{name} must be True or False")
