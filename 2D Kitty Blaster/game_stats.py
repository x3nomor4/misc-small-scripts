class GameStats:

    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.reset_stats()
        self.save = "C:\\Users\\tacti\\Desktop\\Kitty Blaster\\high_score_save.txt"
      # change to user's specified location
        with open(self.save, 'r') as hs:
            self.high_score = int(hs.read())

    def reset_stats(self):
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
