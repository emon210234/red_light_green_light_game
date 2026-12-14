import pygame
import sys
import time
import cv2
import numpy as np

from single_player import should_quit, wait_for_key, win_game, lose_game

def multiplayer_game(pygame, screen, size, sys):

    # Display game rule
    game_rule_image = pygame.image.load('assets/game_rules.png').convert()
    game_rule_image = pygame.transform.scale(game_rule_image, size)
    screen.blit(game_rule_image, (0, 0))
    pygame.display.update()
    
    pygame.mixer.music.load('assets/background_sound.mp3')
    pygame.mixer.music.play()
        
    # Wait for 's' key press to start the game
    wait_for_key(pygame.K_s)

    loading_image = pygame.image.load('assets/loading_image.png').convert()
    loading_image = pygame.transform.scale(loading_image, size)
    screen.blit(loading_image, (0, 0))
    pygame.display.flip()

    green_light_image = pygame.image.load('assets/green_light.png').convert()
    green_light_image = pygame.transform.scale(green_light_image, size)
    red_light_image = pygame.image.load('assets/red_light.png').convert()
    red_light_image = pygame.transform.scale(red_light_image, size)
    
    TIMER_MAX = 4
    TIMER = TIMER_MAX
    maxMove = 6500000
        
    # Webcam capture size, adjust to your preferred size for the top right corner
    cam_width = 760
    cam_height = 200
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, cam_width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, cam_height)

    # Calculate the position for the top left corner
    screen_width, screen_height = size
    cam_pos = (0, 0)  # Top left corner
    frameHeight = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    frameWidth = cap.get(cv2.CAP_PROP_FRAME_WIDTH)

    win = False

    prev = time.time()
    is_green = False  # the first toggle turns the light green
    ref = None  # grayscale frame taken when the light turns red

    time.sleep(5)
    pygame.mixer.music.stop()

    while cap.isOpened() and TIMER >=0:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break

        frame_py = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_py = np.rot90(frame_py)
        frame_py = pygame.surfarray.make_surface(frame_py)
        screen.blit(frame_py, (120,50))
        
        pygame.display.update()

        cur = time.time()

        if cur-prev >= 5:
            prev = cur
            TIMER = TIMER-1
            print(TIMER)

            if not is_green:
                screen.blit(green_light_image, (0, 0))
                print("green")
                # Play Squid-Game-Robot-Sound.mp3
                pygame.mixer.music.load('assets/Squid-Game-Robot-Sound.mp3')
                pygame.mixer.music.play()
                is_green = True

            else:
                screen.blit(red_light_image, (0, 0))
                ref = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                # Stop playing Squid-Game-Robot-Sound.mp3
                pygame.mixer.music.stop()
                is_green = False

            pygame.display.update()

        # Read events once per frame so no key press is lost
        for event in pygame.event.get():
            if should_quit(event):
                cap.release()
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                cap.release()
                return  # back to the menu
            # Space = a player has reached the finish line (only counts on green)
            if is_green and event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                win = True

        if win:
            break

        if not is_green and ref is not None: # red light: check if a player moved
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            frameDelta = cv2.absdiff(ref, gray)
            thresh = cv2.threshold(frameDelta, 20, 255, cv2.THRESH_BINARY)[1]
            change = np.sum(thresh)
            if change>maxMove:
                break

    if win:
        win_game(screen, size, cap)
    else:
        lose_game(screen, size, cap)
