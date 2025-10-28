import pygame
import random
from typing import List, Tuple

class SnakeGame:
    """Classic snake game engine."""
    
    def __init__(self, width: int, height: int, block_size: int) -> None:
        """Initialize the game engine with a window size and block size."""
        self.width = width
        self.height = height
        self.block_size = block_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.clock = pygame.time.Clock()
        self.snake = [(self.width // 2, self.height // 2)]
        self.direction = (0, -1)
        self.food = self.create_food()
        self.score = 0

    def create_food(self) -> Tuple[int, int]:
        """Create food at a random position that is not occupied by the snake."""
        while True:
            food_pos = (random.randint(0, (self.width - self.block_size) // self.block_size) * self.block_size,
                        random.randint(0, (self.height - self.block_size) // self.block_size) * self.block_size)
            if food_pos not in self.snake:
                return food_pos

    def update(self) -> None:
        """Update the game state."""
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0] * self.block_size,
                    head_y + self.direction[1] * self.block_size)
        if new_head in self.snake or new_head[0] < 0 or new_head[0] >= self.width or new_head[1] < 0 or new_head[1] >= self.height:
            raise Exception("Game Over")
        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 1
            self.food = self.create_food()
        else:
            self.snake.pop()

    def draw(self) -> None:
        """Draw the game elements."""
        self.screen.fill((0, 0, 0))
        for block in self.snake:
            pygame.draw.rect(self.screen, (0, 255, 0), pygame.Rect(block[0], block[1], self.block_size, self.block_size))
        pygame.draw.rect(self.screen, (255, 0, 0), pygame.Rect(self.food[0], self.food[1], self.block_size, self.block_size))
        pygame.display.flip()

    def run(self) -> None:
        """Run the game loop."""
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and self.direction != (0, 1):
                        self.direction = (0, -1)
                    elif event.key == pygame.K_DOWN and self.direction != (0, -1):
                        self.direction = (0, 1)
                    elif event.key == pygame.K_LEFT and self.direction != (1, 0):
                        self.direction = (-1, 0)
                    elif event.key == pygame.K_RIGHT and self.direction != (-1, 0):
                        self.direction = (1, 0)
            try:
                self.update()
            except Exception as e:
                print(e)
                running = False
            self.draw()
            self.clock.tick(10)
        pygame.quit()

# main.py would contain the following code to start the game:
# from src.game_engine import SnakeGame
# if __name__ == "__main__":
#     game = SnakeGame(640, 480, 20)
#     game.run()