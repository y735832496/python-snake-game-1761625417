import pygame
import random
from typing import List, Tuple

# game_objects.py

class Snake:
    """Represents the snake in the game."""
    def __init__(self, game_width: int, game_height: int) -> None:
        self segments: List[Tuple[int, int]] = [(game_width // 2, game_height // 2)]
        self.direction: Tuple[int, int] = (0, 0)
        self.grow: int = 0

    def move(self) -> None:
        """Moves the snake by updating its segments' positions."""
        head_x, head_y = self.segments[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        self.segments.insert(0, new_head)
        if self.grow == 0:
            self.segments.pop()
        else:
            self.grow -= 1

    def grow_snake(self) -> None:
        """Increases the length of the snake."""
        self.grow += 1

    def change_direction(self, new_direction: Tuple[int, int]) -> None:
        """Changes the snake's direction."""
        if (self.direction[0] * new_direction[0] == 0 and
                self.direction[1] * new_direction[1] == 0):
            self.direction = new_direction

    def check_collision(self, pos: Tuple[int, int]) -> bool:
        """Checks if the snake has collided with a position."""
        return pos in self.segments

    def get_head(self) -> Tuple[int, int]:
        """Returns the position of the snake's head."""
        return self.segments[0]


class Food:
    """Represents the food in the game."""
    def __init__(self, game_width: int, game_height: int) -> None:
        self.position: Tuple[int, int] = self.create_food(game_width, game_height)

    def create_food(self, game_width: int, game_height: int) -> Tuple[int, int]:
        """Creates food at a random position."""
        return (random.randint(0, (game_width - 1) // 10) * 10,
                random.randint(0, (game_height - 1) // 10) * 10)

    def eaten(self) -> None:
        """Moves the food to a new random position after being eaten."""
        self.position = self.create_food(*self.position[:2])