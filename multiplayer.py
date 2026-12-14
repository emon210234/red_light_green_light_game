import pygame
import sys
import time
import cv2
import numpy as np

def multiplayer_game(pygame, screen, size, sys):

    # Display game rule
    game_rule_image = pygame.image.load('assets/game_rules.png').convert()
    game_rule_image = pygame.transform.scale(game_rule_image, size)
    screen.blit(game_rule_image, (0, 0))
    pygame.display.update()
    
    pygame.mixer.music.load('assets/background_sound.mp3')
    pygame.mixer.music.play()
        
    # Wait for 's' key press to start the game
    start_game = False
    while not start_game:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_s:
                start_game = True
                
    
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
    prevDoll = prev
    isgreen = True

    time.sleep(5)
    pygame.mixer.music.stop()

    while cap.isOpened() and TIMER >=0:
        ret, frame = cap.read()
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
            if isgreen:
                
                screen.blit(green_light_image, (0, 0))
                print("green")
                
                # Play Squid-Game-Robot-Sound.mp3
                pygame.mixer.music.load('assets/Squid-Game-Robot-Sound.mp3')
                pygame.mixer.music.play()

                isgreen = False

            else:
                
                screen.blit(red_light_image, (0, 0))
                ref = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                
                # Stop playing Squid-Game-Robot-Sound.mp3
                pygame.mixer.music.stop()

                isgreen = True

            pygame.display.update()
            

        if isgreen: # when red light, check if player move
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            frameDelta = cv2.absdiff(ref, gray)
            thresh = cv2.threshold(frameDelta, 20, 255, cv2.THRESH_BINARY)[1]
            change = np.sum(thresh)
            if change>maxMove:
                break

        else:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    win = True
                    print("win in location 1")
                    
            if win:
                break

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                cap.release()
                pygame.quit()
                sys.exit()

        
    if win: # in winning case
        pygame.mixer.music.load('assets/victory.mp3')
        pygame.mixer.music.play()
        image_path = f'assets/win.png'
        sequence_image = pygame.image.load(image_path).convert()
        sequence_image = pygame.transform.scale(sequence_image, size)
        screen.blit(sequence_image, (0, 0))
        pygame.display.flip()
            
        # Wait for 'q' key press to quit the game
        quit_game = False
        while not quit_game:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                    quit_game = True
        pygame.mixer.music.stop()

    else:
        pygame.mixer.music.load('assets/game_over.mp3')
        pygame.mixer.music.play()
        for image_number in range(10, 16):
            image_path = f'assets/image_resource/Slide{image_number}.png'
            sequence_image = pygame.image.load(image_path).convert()
            sequence_image = pygame.transform.scale(sequence_image, size)
            screen.blit(sequence_image, (0, 0))
            pygame.display.flip()
            
            # Wait for a short duration between images (e.g., 2 seconds)
            time.sleep(0.3)
        # Wait for 'q' key press to quit the game
        quit_game = False
        while not quit_game:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                    quit_game = True
        pygame.mixer.music.stop()

    if quit_game:    

        cap.release()
        pygame.quit()
        sys.exit()
    
    else:
        current_screen = "start"

        




