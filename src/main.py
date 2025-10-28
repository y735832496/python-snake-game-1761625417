import pygame
from src.game_engine import GameEngine
from src.user_interface import UserInterface

def main() -> None:
    """Main function to run the game."""
    pygame.init()
    game_engine = GameEngine()
    user_interface = UserInterface(game_engine)
    game_engine.run(user_interface)

if __name__ == "__main__":
    main()



# src/game_engine.py

from src.game_objects import Snake, Food
from src.config import Config
import random
import pygame

class GameEngine:
    """GameEngine class to control the game logic and flow."""

    def __init__(self) -> None:
        self.snake = Snake()
        self.food = Food(self.place_food)
        self.score = 0
        self.running = True
        self.clock = pygame.time.Clock()

    def run(self, user_interface: 'UserInterface') -> None:
        """Run the game loop."""
        while self.running:
            self.handle_events()
            self.update_game_state()
            user_interface.render()
            self.clock.tick(Config.FRAME_RATE)

    def handle_events(self) -> None:
        """Handle all the events in the game."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.snake.change_direction('UP')
                elif event.key == pygame.K_DOWN:
                    self.snake.change_direction('DOWN')
                elif event.key == pygame.K_LEFT:
                    self.snake.change_direction('LEFT')
                elif event.key == pygame.K_RIGHT:
                    self.snake.change_direction('RIGHT')

    def update_game_state(self) -> None:
        """Update the game state."""
        if self.check_collisions():
            self.running = False
        self.snake.move()
        if self.snake.head == self.food.position:
            self.score += 1
            self.food.place_food()

    def check_collisions(self) -> bool:
        """Check for collisions."""
        if (self.snake.head[0] >= Config.WINDOW_SIZE[0] or
                self.snake.head[0] < 0 or
                self.snake.head[1] >= Config.WINDOW_SIZE[1] or
                self.snake.head[1] < 0 or
                self.snake.head in self.snake.body[1:]):
            return True
        return False

    def place_food(self) -> None:
        """Place food randomly on the screen."""
        while True:
            x = random.randint(0, Config.WINDOW_SIZE[0] - 1)
            y = random.randint(0, Config.WINDOW_SIZE[1] - 1)
            food_position = (x, y)
            if food_position not in self.snake.body:
                self.food.position = food_position
                break



# src/game_objects.py

from src.config import Config
import pygame

class Snake:
    """Snake class to represent the snake in the game."""

    def __init__(self) -> None:
        self.body = [(Config.WINDOW_SIZE[0] // 2, Config.WINDOW_SIZE[1] // 2)]
        self.direction = 'RIGHT'
        self.speed = Config.SNAKE_SPEED

    def change_direction(self, new_direction: str) -> None:
        """Change the direction of the snake."""
        if new_direction in Config.VALID_DIRECTIONS and \
                not (self.direction == 'UP' and new_direction == 'DOWN') and \
                not (self.direction == 'DOWN' and new_direction == 'UP') and \
                not (self.direction == 'LEFT' and new_direction == 'RIGHT') and \
                not (self.direction == 'RIGHT' and new_direction == 'LEFT'):
            self.direction = new_direction

    def move(self) -> None:
        """Move the snake."""
        head_x, head_y = self.body[0]
        if self.direction == 'UP':
            head_y -= self.speed
        elif self.direction == 'DOWN':
            head_y += self.speed
        elif self.direction == 'LEFT':
            head_x -= self.speed
        elif self.direction == 'RIGHT':
            head_x += self.speed
        new_head = (head_x, head_y)
        self.body = [new_head] + self.body[:-1]

class Food:
    """Food class to represent the food in the game."""

    def __init__(self, place_food_function: callable) -> None:
        self.position = None
        self.place_food = place_food_function

    def place_food(self) -> None:
        """Place food at a new random position."""
        raise NotImplementedError("This method should be implemented by the subclass.")



# src/user_interface.py

import pygame
from src.config import Config
from src.game_engine import GameEngine

class UserInterface:
    """UserInterface class to handle the rendering of the game."""

    def __init__(self, game_engine: GameEngine) -> None:
        self.game_engine = game_engine
        self.screen = pygame.display.set_mode(Config.WINDOW_SIZE)
        pygame.display.set_caption('Python Snake Game')

    def render(self) -> None:
        """Render the game."""
        self.screen.fill(Config.BACKGROUND_COLOR)
        self.render_snake()
        self.render_food()
        self.render_score()
        pygame.display.flip()

    def render_snake(self) -> None:
        """Render the snake."""
        for segment in self.game_engine.snake.body:
            pygame.draw.rect(self.screen, Config.SNAKE_COLOR, pygame.Rect(segment[0], segment[1], Config.SEGMENT_SIZE, Config.SEGMENT_SIZE))

    def render_food(self) -> None:
        """Render the food."""
        food_position = self.game_engine.food.position
        pygame.draw.rect(self.screen, Config.FOOD_COLOR, pygame.Rect(food_position[0], food_position[1], Config.SEGMENT_SIZE, Config.SEGMENT_SIZE))

    def render_score(self) -> None:
        """Render the score."""
        font = pygame.font.Font(None, 36)
        score_text = font.render(f'Score: {self.game_engine.score}', True, Config.TEXT_COLOR)
        self.screen.blit(score_text, (0, 0))



# src/config.py

# Configuration settings for the game
WINDOW_SIZE = (640, 480)
FRAME_RATE = 10
SEGMENT_SIZE = 20
SNAKE_SPEED = 20
VALID_DIRECTIONS = ['UP', 'DOWN', 'LEFT', 'RIGHT']
BACKGROUND_COLOR = (0, 0, 0)
SNAKE_COLOR = (0, 255, 0)
FOOD_COLOR = (255, 0, 0)
TEXT_COLOR = (255, 255, 255)