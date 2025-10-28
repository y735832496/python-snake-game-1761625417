import unittest
from game_engine import GameEngine
from game_objects import Snake, Food
from user_interface import UserInterface

class TestGameEngine(unittest.TestCase):
    """Test cases for the GameEngine class."""
    
    def setUp(self) -> None:
        self.engine = GameEngine()
        self.engine.snake = Snake()
        self.engine.food = Food()
        self.engine.ui = UserInterface()

    def test_game_initialization(self) -> None:
        """Test if the game initializes correctly."""
        self.assertIsNotNone(self.engine.snake)
        self.assertIsNotNone(self.engine.food)
        self.assertIsNotNone(self.engine.ui)

    def test_food_consumption(self) -> None:
        """Test if the snake grows after consuming food."""
        initial_length = len(self.engine.snake.body)
        self.engine.food.position = self.engine.snake.body[0]
        self.engine.update_game_state()
        self.assertGreater(len(self.engine.snake.body), initial_length)

    def test_collision_with_wall(self) -> None:
        """Test if the game ends when the snake collides with the wall."""
        self.engine.snake.body[0] = (0, 0)
        self.engine.snake.direction = (1, 0)
        self.engine.update_game_state()
        self.assertTrue(self.engine.game_over)

    def test_collision_with_self(self) -> None:
        """Test if the game ends when the snake collides with itself."""
        self.engine.snake.body = [(5, 5), (5, 4), (5, 3)]
        self.engine.snake.direction = (0, 1)
        self.engine.update_game_state()
        self.assertTrue(self.engine.game_over)

    def test_score_tracking(self) -> None:
        """Test if the score is correctly tracked."""
        self.engine.food.position = self.engine.snake.body[0]
        self.engine.update_game_state()
        self.assertEqual(self.engine.score, 10)

if __name__ == '__main__':
    unittest.main()