# Star Fighter
# An arcade shoot 'em up (shmup) set in outer space.
# Written in: Python 3.13, pygame-ce 2.5.5
# Author: Francis Michael Tayag
#   > Email: franztayag@gmail.com
#   > GitHub: github.com/fmtayag

import pygame, os, time, pickle
from pygame.locals import *
from utils.player_prefs import PlayerPrefs
from level.scenes import *
from config.defines import FPS, WIN_RES, TITLE
from utils.muda import (
    load_img, 
    SceneManager
)
os.environ["SDL_VIDEO_CENTERED"] = "1"

pygame.init()
pygame.mixer.init()

# Game loop ====================================================================

def main():
    # Load / create PlayerPrefs object
    PlayerPrefs()._load_data()
    P_Prefs = PlayerPrefs()

    # Play music
    pygame.mixer.music.load("src/assets/sfx/ost_fighter.ogg")
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(P_Prefs.music_vol)
    
    # Set window flags
    window_flags = HWACCEL | DOUBLEBUF
    if P_Prefs.is_fullscreen:
        window_flags = window_flags | FULLSCREEN
    if P_Prefs.is_frameless:
        window_flags = window_flags | NOFRAME

    # Initialize the window
    window = None
    if P_Prefs.is_fullscreen:
        window = pygame.display.set_mode((pygame.display.Info().current_w, pygame.display.Info().current_h), window_flags)
    else:
        w = int(WIN_RES["w"]) * SCALE
        h = int(WIN_RES["h"]) * SCALE
        window = pygame.display.set_mode((w,h), window_flags)
    
    pygame.display.set_caption(TITLE)
    pygame.display.set_icon(load_img("icon.png", IMG_DIR, 1))
    pygame.mouse.set_visible(False)

    # Create a scene manager
    manager = SceneManager(TitleScene(P_Prefs))

    # Create Render target
    render_target = pygame.Surface((WIN_RES["w"], WIN_RES["h"]))

    # Loop variables
    clock = pygame.time.Clock()
    running = True
    prev_time = time.time()
    dt = 0

    PlayerPrefs().save_data()
    # pygame.quit() # TODO: Temporary, don't open the window
    while running:
        # Fill window
        window.fill("BLACK")

        # Lock FPS
        clock.tick(FPS)
        #pygame.display.set_caption(f"{TITLE} (FPS: {round(clock.get_fps(),2)})")

        # Calculate delta time
        now = time.time()
        dt = now - prev_time
        prev_time = now

        # Check for QUIT event
        if pygame.event.get(QUIT) or \
           (type(manager.scene) == TitleScene and manager.scene.exit): # This is a dumb hack but it will work for now.
            # Save player preferences
            PlayerPrefs().save_data()
            
            # Exit loop and function
            running = False
            return

        # Call scene methods    
        manager.scene.handle_events(pygame.event.get())
        manager.scene.update(dt)
        manager.scene.draw(render_target)   

        # Draw screen
        
        if (window_flags & FULLSCREEN) != 0:
            xscale = window.get_width() / WIN_RES["w"] / 2
            yscale = window.get_height() / WIN_RES["h"]
            targetx = int(WIN_RES["w"] * xscale)
            targety = int(WIN_RES["h"] * yscale)

            #window.blit(pygame.transform.scale(render_target, (round(WIN_RES["w"]*2.25), targety)), (window.get_rect().width / 2 - WIN_RES["w"]*1.125, 0))
            window.blit(
                pygame.transform.scale(
                    render_target,
                    (targetx, targety)
                ), 
                (window.get_width() / 2 - targetx / 2,0)
            )
        else:
            window.blit(pygame.transform.scale(render_target,(window.get_width(), window.get_height())),(0,0))

        pygame.display.flip()

if __name__ == "__main__":
    # Run main
    main()

    # Quit pygame
    pygame.quit()