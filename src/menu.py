

def print_menu() -> None:
    """Display the main maze menu."""
    print("1. Re-generate a new maze")
    print("2. Show/Hide shortest path")
    print("3. Change maze colors")
    print("4. Quit")


def get_choice() -> str:
    """Display the main menu and return the user's choice."""
    print_menu()
    choice = input("choice: ")
    return choice


def print_color_menu() -> None:
    """Display the available wall colors."""
    print("=== choose for color the walls ===")
    print("1. Red")
    print("2. Green")
    print("3. Yellow")
    print("4. Blue")
    print("5. Magenta")
    print("6. Cyan")
    print("7. Default")
    print("0. Return")


def get_color_wall_choice() -> str:
    """Return the user's wall color choice."""
    print_color_menu()
    choice = input("choice: ")
    return choice


def print_color_pattern_menu() -> None:
    """Display the available colors for the 42 pattern."""
    print("=== choose a color for 42 ===")
    print("1. Red")
    print("2. Green")
    print("3. Yellow")
    print("4. Blue")
    print("5. Magenta")
    print("6. Cyan")
    print("7. Default")
    print("0. Return")


def get_color_pattern_choice() -> str:
    """Return the user's 42 pattern color choice."""
    print_color_pattern_menu()
    choice = input("choice: ")
    return choice


def print_colors_menu() -> None:
    """Display the color customization menu."""
    print("=== choose what to change ===")
    print("1. the color of the walls")
    print("2. the color of 42")
    print("0. Return")


def get_color_choice() -> str:
    """Return the user's color customization choice."""
    print_colors_menu()
    choice = input("choice: ")
    return choice


def choose_color(choice: str, current_color: str,
                 default_color: str) -> str:
    """Return the selected color or preserve the current color."""
    if choice == "1":
        color = "Red"
    elif choice == "2":
        color = "Green"
    elif choice == "3":
        color = "Yellow"
    elif choice == "4":
        color = "Blue"
    elif choice == "5":
        color = "Magenta"
    elif choice == "6":
        color = "Cyan"
    elif choice == "7":
        color = default_color
    else:
        color = current_color
    return color
