import json
import pygame

from config.defines import USERDAT_FILE

class PlayerPrefs:
    _instance = None 

    def __new__(cls, *_, **__):
        if cls._instance is None: 
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def _load_data(self) -> None:
        try:
            with open(USERDAT_FILE, 'rb') as f:
                data: dict = json.load(f)
                for key, value in data.items():
                    setattr(self, key, value)
        except (FileNotFoundError, json.JSONDecodeError):
            self._set_defaults()

    def save_data(self) -> None:
        data = {
            key: value for key, value in self.__dict__.items()
            if not key.startswith("_") # skip internal attributes
        }
        with open(USERDAT_FILE, "w") as f:
            json.dump(data, f, indent=4)

    def _set_defaults(self) -> None:
        # Preferences
        self.is_fullscreen: bool = False
        self.is_frameless: bool = False
        self.music_vol: float  = 0.40
        self.sfx_vol: float = 0.30
        self.game_difficulty: int = 0
        self.hp_pref: int = 0
        self.can_pause: bool = False

        # Controls
        self.key_up: int = pygame.K_UP
        self.key_down: int = pygame.K_DOWN
        self.key_left: int = pygame.K_LEFT
        self.key_right: int = pygame.K_RIGHT
        self.key_fire: int = pygame.K_z
        self.key_back: int = pygame.K_x

        # TODO: We do not persist this per session. Save this to a Session 'memory' class instead.
        self.score: int = 0
        self.title_selected: int = 0
        self.options_scene_selected: int = 0