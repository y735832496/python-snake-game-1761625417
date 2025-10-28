import sys
import pygame
from pygame.locals import *
from game_engine import GameEngine
from game_objects import Snake, Food
from config import Config

class UserInterface:
    """User Interface for the Python Snake Game."""
    
    def __init__(self, engine: GameEngine):
        """Initialize the user interface with the game engine."""
        self.engine = engine
        self.screen = pygame.display.set_mode((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT))
        pygame.display.set_caption('Python Snake Game')
        self.clock = pygame.time.Clock()
    
    def run(self):
        """Run the game loop."""
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        running = False
                    self.engine.handle_keydown(event.key)
            
            self.engine.update()
            self.render()
            self.clock.tick(Config.FPS)
        
        pygame.quit()
        sys.exit()
    
    def render(self):
        """Render the game state to the screen."""
        self.screen.fill(Config.BACKGROUND_COLOR)
        self.engine.snake.render(self.screen)
        self.engine.food.render(self.screen)
        font = pygame.font.Font(None, 36)
        score_text = font.render(f'Score: {self.engine.score}', True, Config.TEXT_COLOR)
        self.screen.blit(score_text, (5, 5))
        pygame.display.flip()

if __name__ == '__main__':
    pygame.init()
    engine = GameEngine()
    ui = UserInterface(engine)
    ui.run()