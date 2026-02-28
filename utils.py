"""Utility functions for the RPG Battle System."""

def clear_screen():
    """Clear the console screen."""
    import os
    os.system("cls" if os.name == "nt" else "clear")


def print_separator(char="-", length=50):
    """Print a separator line."""
    print(char * length)


def print_header(text, char="="):
    """Print a formatted header."""
    border = char * (len(text) + 4)
    print(f"\n{border}")
    print(f"| {text} |")
    print(f"{border}\n")


def print_battle_status(hero, enemy):
    """Print the current battle status."""
    print_separator("-")
    print(f"{hero.name:^25} | {enemy.name:^25}")
    print(f"HP: {hero.hp}/{hero.max_hp:^15} | HP: {enemy.hp}/{enemy.max_hp:^15}")
    print(f"ATK: {hero.attack_power:^19} | ATK: {enemy.attack_power:^19}")
    print_separator("-")


def get_yes_no_input(prompt):
    """Get a yes/no input from user."""
    while True:
        response = input(prompt).lower().strip()
        if response in ["y", "yes"]:
            return True
        elif response in ["n", "no"]:
            return False
        print("Please enter 'y' or 'n'.")


def get_menu_choice(prompt, options):
    """Get a menu choice from user."""
    while True:
        print(prompt)
        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")
        try:
            choice = int(input("\nYour choice: "))
            if 1 <= choice <= len(options):
                return choice
            print(f"Please enter a number between 1 and {len(options)}.")
        except ValueError:
            print("Please enter a valid number.")


def format_stats(hero):
    """Format hero stats for display."""
    stats = f"""
    ╔════════════════════════════╗
    ║  {hero.name:<24}  ║
    ║  Level: {hero.level:<20} ║
    ║  HP: {hero.hp}/{hero.max_hp:<17} ║
    ║  Attack: {hero.attack_power:<18} ║
    ║  Potions: {hero.potions:<18} ║
    ║  Gold: {hero.gold:<20} ║
    ║  XP: {hero.xp}/{hero.xp_to_level:<16} ║
    ╚════════════════════════════╝
    """
    return stats
