class Settings:

    def __init__(self):
        self.screen_width = 1250
        self.screen_height = 640
        self.bg_color = (255, 105, 190)

        self.ship_speed = 2
        self.ship_limit = 3

        self.bullet_speed = 5
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (10, 50, 145)

        self.bullets_allowed = 4

        #self.alien_speed = 1.1
        self.fleet_drop_speed = 1.3333
        #self.fleet_direction = 1
        self.speedup_scale = 1.099
        self.score_scale = 1.55

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.ship_speed = 2
        self.bullet_speed = 5
        self.alien_speed = 1.1
        self.fleet_direction = 1

        self.alien_points = 40

    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.fleet_drop_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
