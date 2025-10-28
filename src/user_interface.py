import pygame
from pygame.locals import *
from src.game_engine import GameEngine
from src.game_objects import Snake, Food
import src.config as config

class UserInterface:
    """
    UserInterface class to handle the game's user interface.
    """

    def __init__(self, game_engine: GameEngine) -> None:
        """
        Initialize the user interface with the game engine.
        :param game_engine: The instance of the game engine.
        """
        self.game_engine = game_engine
        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
        pygame.display.set_caption('Python Snake Game')

    def draw(self) -> None:
        """
        Draw the game state onto the screen.
        """
        self.screen.fill(config.BG_COLOR)
        self.draw_snake()
        self.draw_food()
        self.draw_score()
        pygame.display.flip()

    def draw_snake(self) -> None:
        """
        Draw the snake onto the screen.
        """
        for segment in self.game_engine.snake.segments:
            pygame.draw.rect(self.screen, config.SNAKE_COLOR, segment)

    def draw_food(self) -> None:
        """
        Draw the food onto the screen.
        """
        pygame.draw.rect(self.screen, config.FOOD_COLOR, self.game_engine.food.position)

    def draw_score(self) -> None:
        """
        Draw the score onto the screen.
        """
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {self.game_engine.score}", True, config.SCORE_COLOR)
        self.screen.blit(score_text, (0, 0))

    def run(self) -> None:
        """
        Run the game loop.
        """
        clock = pygame.time.Clock()
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN:
                    if event.key == K_UP:
                        self.game_engine.snake.change_direction('up')
                    elif event.key == K_DOWN:
                        self.game_engine.snake.change_direction('down')
                    elif event.key == K_LEFT:
                        self.game_engine.snake.change_direction('left')
                    elif event.key == K_RIGHT:
                        self.game_engine.snake.change_direction('right')

            try:
                self.game_engine.update()
            except Exception as e:
                print(f"Game error: {e}")
                running = False

            self.draw()
            clock.tick(config.FPS)
        pygame.quit()