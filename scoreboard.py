import pygame.font
from pygame.sprite import Group

from snowman import Snowman
from utils import resource_path

class Scoreboard:
    """A class to report scoring information."""

    def __init__(self, ai_game):
        """Initialize scorekeeping attributes."""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        # Font settings for scoring information.
        self.text_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)

        # Prepare the initial score image.
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_snowmen()
        self.prep_volume()

    def prep_score(self):
        """Turn the score into a rendered image."""
        rounded_score = round(self.stats.score, -1)
        # A negative number as second argument of "round" makes the number close to 10,100,1000 ecc.
        score_str = f"{rounded_score:,}"
        # f is a format specifier: here it will insert "," where it is appropriate.
        self.score_image = self.font.render(score_str, True, 
                    self.text_color, self.settings.bg_color)
        
        # Display the score at the top right of the screen.
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_high_score(self):
        """Turn the high score into a rendered image."""
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"{high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True, 
                    self.text_color, self.settings.bg_color)
        
        # Center the high score at the top of the screen.
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.screen_rect.top
    
    def prep_level(self):
        """Turn the level into a rendered image."""
        level_str = str(self.stats.level)
        self.level_image = self.font.render(level_str, True, 
                    self.text_color, self.settings.bg_color)
        
        # Position the level below the score.
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_snowmen(self):
        """Show how many snowmen are left."""
        self.snowmen = Group()
        for snowman_number in range(self.stats.snowmen_left):
            snowman = Snowman(self.ai_game)
            snowman.rect.x = 10 + snowman_number * snowman.rect.width
            snowman.rect.y = 10
            self.snowmen.add(snowman)

    def prep_volume(self):
        """Prepare the volume icon below the level counter."""
        volume_enabled = getattr(self.ai_game, "volume_enabled", True)
        icon_name = "images/volume-on.png" if volume_enabled else "images/volume-off.png"
        icon = pygame.image.load(resource_path(icon_name))
        self.volume_image = pygame.transform.smoothscale(icon, (48, 48))
        self.volume_rect = self.volume_image.get_rect()
        self.volume_rect.right = self.level_rect.right
        self.volume_rect.top = self.level_rect.bottom + 10

    def show_score(self):
        """Draw score, snowmen and level to the screen."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.volume_image, self.volume_rect)
        self.snowmen.draw(self.screen)

    def check_high_score(self):
        """Check to see if there's a new high score."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()