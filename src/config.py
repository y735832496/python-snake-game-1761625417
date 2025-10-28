class Config:
    """Configuration for the Python Snake Game."""
    
    SCREEN_WIDTH: int = 640
    SCREEN_HEIGHT: int = 480
    SCREEN_TITLE: str = "Python Snake Game"
    
   蛇的移动速度
    SNAKE_SPEED: int = 10
    
    食物出现的间隔
    FOOD_SPAWN_INTERVAL: int = 100
    
    蛇的初始长度
    SNAKE_INIT_LENGTH: int = 3
    
    蛇的颜色
    SNAKE_COLOR: tuple = (0, 255, 0)
    
    食物的颜色
    FOOD_COLOR: tuple = (255, 0, 0)
    
    背景颜色
    BACKGROUND_COLOR: tuple = (0, 0, 0)
    
    字体大小
    FONT_SIZE: int = 20
    
    分数增加的值
    SCORE_INCREMENT: int = 10