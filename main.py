"""
RPG Battle System - Main Entry Point

A polished, feature-rich turn-based RPG battle system with multiple enemy types,
leveling, experience, gold, special skills, and difficulty modes.

Run this file to start the game!
"""

from game import Game


def main():
    """Start the game."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
