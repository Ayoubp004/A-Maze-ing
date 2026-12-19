
def reading(file_name: str) -> dict[str, str] | None:
    """Read and validate the maze configuration file."""
    required_keys: list[str] = ["WIDTH", "HEIGHT", "ENTRY", "EXIT",
                                "PERFECT", "OUTPUT_FILE"]
    allowed_keys: list[str] = required_keys + ["SEED"]
    int_keys: list[str] = ["WIDTH", "HEIGHT", "SEED"]
    bool_list: list[str] = ["True", "False"]
    position_list: list[str] = ["ENTRY", "EXIT"]
    positions: dict[str, tuple[int, int]] = {}
    try:
        with open(file_name, "r") as file:
            result: dict[str, str] = {}
            for line in file:
                line = line.strip()
                if line == "" or line.startswith('#'):
                    continue
                part = line.split("=")
                if len(part) != 2 or part[0] == "" or part[1] == "":
                    raise ValueError(f"Invalid configuration line: {line}")
                if part[0].strip() in result:
                    raise ValueError(f"Error: Duplicate key:"
                                     f" {part[0].strip()}")
                result[part[0].strip()] = part[1].strip()
            for n in required_keys:
                if n not in result:
                    raise ValueError(f"Error: Missing required key: {n}")
            for n in result.keys():
                if n not in allowed_keys:
                    raise ValueError(f"Error: Unknown configuration key: {n}")
            for n in int_keys:
                try:
                    if n not in result:
                        continue
                    int(result[n])
                except ValueError:
                    print(f"Error: {n} must be an integer")
                    return None
            if int(result["WIDTH"]) <= 0:
                raise ValueError("WIDTH must be greater than 0")
            if int(result["WIDTH"]) >= 53:
                raise ValueError("WIDTH must be smaller than 53")
            if int(result["HEIGHT"]) <= 0:
                raise ValueError("HEIGHT must be greater than 0")
            if int(result["HEIGHT"]) >= 26:
                raise ValueError("HEIGHT must be smaller than 26")
            if result["PERFECT"] not in bool_list:
                raise ValueError("PERFECT must be True or False")
            width = int(result["WIDTH"])
            height = int(result["HEIGHT"])
            for n in position_list:
                try:
                    x, y = result[n].split(",")
                    x_int = int(x)
                    y_int = int(y)
                    positions[n] = (x_int, y_int)
                except ValueError:
                    print(f"Error: {n} must contain two integers "
                          "separated by a comma")
                    return None
                if (x_int < 0 or y_int < 0
                   or x_int >= width or y_int >= height):
                    raise ValueError(f"{n} is out of maze bounds")
            if positions["ENTRY"] == positions["EXIT"]:
                raise ValueError("ENTRY and EXIT must be different")
    except OSError as error:
        print(error)
        return None
    except ValueError as error:
        print(f"Error: {error}")
        return None
    return result
