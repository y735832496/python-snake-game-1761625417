from typing import List, Tuple
import pygame
import random

class Snake:
    """Represents the snake in the game."""
    
    def __init__(self, game_width: int, game_height: int) -> None:
        self.game_width = game_width
        self.game_height = game_height
        self.size = 10
        self segments = [(game_width // 2, game_height // 2)]
        self.velocity = (0, 0)
        self.growing = False

    def move(self) -> None:
        """Moves the snake based on its velocity."""
        head_x, head_y = self.segments[0]
        new_head = (head_x + self.velocity[0] * self.size, head_y + self.velocity[1] * self.size)
        if self.growing:
            self.segments.insert(0, new_head)
            self.growing = False
        else:
            self.segments.insert(0, new_head)
            self.segments.pop()

    def grow(self) -> None:
        """Increases the length of the snake."""
        self.growing = True

    def collision_with_boundaries(self) -> bool:
        """Checks if the snake has collided with the game boundaries."""
        head_x, head_y = self.segments[0]
        return (head_x < 0 or head_x >= self.game_width or
                head_y < 0 or head_y >= self.game_height)

    def collision_with_self(self) -> bool:
        """Checks if the snake has collided with itself."""
        head = self.segments[0]
        return head in self.segments[1:]

    def get_head_position(self) -> Tuple[int, int]:
        """Returns the position of the snake's head."""
        return self.segments[0]

    def get_segments(self) -> List[Tuple[int, int]]:
        """Returns the list of positions of the snake's segments."""
        return self.segments


class Food:
    """Represents the food in the game."""
    
    def __init__(self, game_width: int, game_height: int) -> None:
        self.position = self.create_food_position(game_width, game_height)

    def create_food_position(self, game_width: int, game_height: int) -> Tuple[int, int]:
        """Creates a new food position within the game boundaries."""
        return (random.randint(0, (game_width - 10) // 10) * 10,
                random.randint(0, (game_height - 10) // 10) * 10)

    def get_position(self) -> Tuple[int, int]:
        """Returns the position of the food."""
        return self.position


class Game:
    """Represents the game."""
    
    def __init__(self, width: int, height: int) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()
        self.snake = Snake(width, height)
        self.food = Food(width, height)
        self.running = True
        self.score = 0

    def run(self) -> None:
        """Runs the game loop."""
        while self.running:
            self.handle_events()
            self.update_game_state()
            self.render()
            self.check_game_over()

    def handle_events(self) -> None:
        """Handles pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.snake.velocity = (0, -1)
                elif event.key == pygame.K_DOWN:
                    self.snake.velocity = (0, 1)
                elif event.key == pygame.K_LEFT:
                    self.snake.velocity = (-1, 0)
                elif event.key == pygame.K_RIGHT:
                    self.snake.velocity = (1, 0)

    def update_game_state(self) -> None:
        """Updates the game state."""
        self.snake.move()
        if self.snake.get_head_position() == self.food.get_position():
            self.snake.grow()
            self.food = Food(self.screen.get_width(), self.screen.get_height())
            self.score += 1

    def render(self) -> None:
        """Renders the game."""
        self.screen.fill((0, 0, 0))
        for segment in self.snake.get_segments():
            pygame.draw.rect(self.screen, (0, 255, 0), pygame.Rect(segment[0], segment[1], 10, 10))
        pygame.draw.rect(self.screen, (255, 0, 0), pygame.Rect(self.food.get_position()[0], self.food.get_position()[1], 10, 10))
        pygame.display.flip()

    def check_game_over(self) -> None:
        """Checks for game over conditions."""
        if self.snake.collision_with_boundaries() or self.snake.collision_with_self():
            self.running = False