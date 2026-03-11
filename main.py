# Import necessary packages

import pygame
import pygame_textinput
import time

# Import necessary functions from other files

from Settings import *
from SlotsGame.MainSlotGame import SlotsGame
from Keno.MainKenoGame import KenoGame
from CrashGame.MainCrashGame import CrashGame
from MinesGame.MainMineGame import MineGame
from commonCode import CommonCode

# Initialise Pygame
pygame.init()

# Define the background colour using RGB color coding.
background_colour = (234, 212, 252)

# Set the basic settings and parameters of screen
gameDisplay = pygame.display.set_mode((display_width, display_height))
pygame.display.set_caption("WhiteHawk Casino")
gameIcon = pygame.image.load(r'images\money_icon.png')
pygame.display.set_icon(gameIcon)
clock = pygame.time.Clock()

# Fill the background colour to the screen
gameDisplay.fill(background_colour)

# Update the display using flip
pygame.display.flip()

# Background Images
Start_Screen_Background = pygame.image.load(Start_Screen_Image)
Profiles_Background = pygame.image.load(Profiles_Background_Image)
Username_Background = pygame.image.load(Username_Background_Image)
Initial_Password_Background = pygame.image.load(Initial_Password_Background_Image)
Password_Background = pygame.image.load(Password_Background_Image)
Game_Selection_Background = pygame.image.load(Game_Selection_Background_Image)
Settings_Background = pygame.image.load(Settings_Background_Image)
Loading_Screen_Background = pygame.image.load(Loading_Screen_Image)

# Help Screens
Initial_Help_Background = pygame.image.load(Initial_Help_Background_Image )

# Button Images
Back_Button_Image = pygame.image.load(Back_Button)
Back_Button_Image_Bright = pygame.image.load(Back_Button_Bright)
Start_Button_Image = pygame.image.load(r'images\start_image.png')
Start_Button_Image_Bright = pygame.image.load(r'images\start_image_BRIGHT.png')
Profile_Button = pygame.image.load(r'images\Profiles_Sprites\profile_button.png')
Profile_Button_Bright = pygame.image.load(r'images\Profiles_Sprites\profile_button_BRIGHT.png')
Slots_Button = pygame.image.load(r'images\Game_Select_Sprites\slots_button.png')
Slots_Button_Bright = pygame.image.load(r'images\Game_Select_Sprites\slots_button_BRIGHT.png')
Keno_Button = pygame.image.load(r'images\Game_Select_Sprites\keno_button.png')
Keno_Button_Bright = pygame.image.load(r'images\Game_Select_Sprites\keno_button_BRIGHT.png')
Crash_Button = pygame.image.load(r'images\Game_Select_Sprites\crash_button.png')
Crash_Button_Bright = pygame.image.load(r'images\Game_Select_Sprites\crash_button_BRIGHT.png')
Mines_Button = pygame.image.load(r'images\Game_Select_Sprites\mines_button.png')
Mines_Button_Bright = pygame.image.load(r'images\Game_Select_Sprites\mines_button_BRIGHT.png')
Settings_Button = pygame.image.load(r'images\Game_Select_Sprites\settings_button.png')
Settings_Button_Bright = pygame.image.load(r'images\Game_Select_Sprites\settings_button_BRIGHT.png')
Delete_Profile_Image = pygame.image.load(r'images\delete_profile_button.png')
Delete_Profile_Image_Bright = pygame.image.load(r'images\delete_profile_button_BRIGHT.png')

# Profile Images
Profile_Image_1 = pygame.image.load(r'images\Profiles_Sprites\profile_icon_1.png')


# The following functions that end in _background all are used to blit each background image for each specific section

def profiles_background(x, y):
    gameDisplay.blit(Profiles_Background, (x, y))


def username_background(x, y):
    gameDisplay.blit(Username_Background, (x, y))


def initial_background(x, y):
    gameDisplay.blit(Initial_Password_Background, (x, y))


def password_background(x, y):
    gameDisplay.blit(Password_Background, (x, y))


def game_selection_background(x, y):
    gameDisplay.blit(Game_Selection_Background, (x, y))


def loading_screen(x, y):
    gameDisplay.blit(Loading_Screen_Background, (x, y))


def start_screen_background(x, y):
    gameDisplay.blit(Start_Screen_Background, (x, y))


def settings_background(x, y):
    gameDisplay.blit(Settings_Background, (x, y))


# Create the button function that uses images as buttons (by pulling it from the CommonCode folder)
def image_button(img, img_highlighted, x, y, w, h, action=None):
    CC = CommonCode(gameDisplay)
    CC.image_button(img, img_highlighted, x, y, w, h, action)


def load_user_data():  # Function that loads user_data and puts into a readable list for the code
    f = open('User_Data.txt', 'r')  # Opens the data txt file
    players = []  # Creates an empty array, ready to store player data

    Lines = f.readlines()  # Reads all lines in the txt file

    # Strips the newline character
    for line in Lines:  # For each line in the txt file
        line = line.split()  # Split each line
        players.append(line)  # Append each line as a separate array, in the players array, creating a 2d array

    return players


def load_profile(profile_num):
    players = load_user_data()
    players[0] = [str(profile_num)]
    # print(players)

    # Opens the file and writes new number for current user
    f = open('User_Data.txt', 'w')
    for line in players:
        f.write(' '.join(line))
        f.write("\n")
    f.close()
    enter_password(players, profile_num)


# Function that lets user enter their password
def enter_password(players, profile_num):
    current_player_data = players[profile_num]  # Get the current player data

    textinput = pygame_textinput.TextInputVisualizer()  # Initialize pygame text input
    password = True

    while password:  # While password enter function is running

        events = pygame.event.get()
        # Text Input
        # Feed it with events every frame
        textinput.update(events)

        for event in events:
            if event.type == pygame.QUIT:  # If the user wants to quit the game
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:  # If the enter (or return) key is clicked
                    if textinput.value == current_player_data[1]:
                        textinput.value = ''
                        password = False

            password_background(0, 0)  # Blit the password background

            image_button(Back_Button_Image, Back_Button_Image_Bright, 1449, 31,
                         Back_Button_Image.get_width(),
                         Back_Button_Image.get_height(), profile_selection_screen)

            gameDisplay.blit(textinput.surface, (622, 520))

            pygame.display.update()
            clock.tick(60)

    game_selection_screen()


def new_user(profile_num):
    players = load_user_data()
    players[0] = [str(profile_num)]

    textinput = pygame_textinput.TextInputVisualizer()  # Initialize pygame text input
    username_selection = True

    while username_selection:

        events = pygame.event.get()
        # Text Input
        # Feed it with events every frame
        textinput.update(events)

        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:  # If the enter (or return) key is clicked
                    print(f" '{textinput.value}'")
                    if textinput.value != '' and len(textinput.value) <= 12:
                        username = textinput.value
                        # print(username)
                        textinput.value = ''
                        username_selection = False

            username_background(0, 0)

            gameDisplay.blit(textinput.surface, (617, 419))

            pygame.display.update()
            clock.tick(60)

    password_selection = True

    while password_selection:

        events = pygame.event.get()
        # Text Input
        # Feed it with events every frame
        textinput.update(events)

        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:  # If the enter (or return) key is clicked
                    if textinput.value != '':
                        if textinput.value != '' and len(textinput.value) <= 12:
                            password = textinput.value
                            # print(password)
                            password_selection = False

            initial_background(0, 0)

            gameDisplay.blit(textinput.surface, (617, 419))

            pygame.display.update()
            clock.tick(60)

    username = username.replace(" ", "")
    password = password.replace(" ", "")

    user_data = [username, password, "10000"]  # Creates an empty list to append to
    print(user_data)
    players[profile_num] = user_data  # Replaces old line with new user data

    # Opens the file and writes new number for current user
    f = open('User_Data.txt', 'w')
    for line in players:
        f.write(' '.join(line))
        f.write("\n")
    f.close()

    help_screen = True

    while help_screen:

        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:  # If the space bar is clicked
                    print("Spacebar been clicked")
                    help_screen = False

        gameDisplay.blit(Initial_Help_Background, (0, 0))

        pygame.display.update()
        clock.tick(60)

    game_selection_screen()


def delete_profile():  # Function for replacing profile line with "USER_EMPTY" string, hence wiping the profile
    players = load_user_data()  # Load user_data

    key = players[0]  # Finds which profile is active
    key = int(key[0])  # converts it into an int (so it can be searchable)
    players[key] = ['USER_EMPTY']  # resets the entire line to that string, letting game know it isn't a 'real' profile

    f = open('User_Data.txt', 'w')
    for line in players:
        f.write(' '.join(line))
        f.write("\n")
    f.close()

    profile_selection_screen()


def display_info():
    players = load_user_data()  # Load user_data

    key = players[0]  # Finds which profile is active
    key = int(key[0])  # converts it into an int (so it can be searchable)
    current_player_data = players[key]

    largeText = pygame.font.Font(Base_Font, 50)
    TextSurf, TextRect = text_objects_white(f"${current_player_data[2]}", largeText)
    TextRect.center = (800, 72)
    gameDisplay.blit(TextSurf, TextRect)


def pre_loading_screen():
    CC = CommonCode(gameDisplay)
    CC.loading_screen()
    profile_selection_screen()


def start_screen():
    running = True

    while running:
        # Pygame Quit Function
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        start_screen_background(0, 0)

        image_button(Start_Button_Image, Start_Button_Image_Bright, 548, 735,
                     Start_Button_Image.get_width(),
                     Start_Button_Image.get_height(), pre_loading_screen)

        pygame.display.update()
        clock.tick(60)


def profile_selection_screen():
    profiles = True

    all_player_data = load_user_data()
    print(all_player_data)

    while profiles:
        # Pygame Quit Function
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:  # If the space bar is clicked
                    game_selection_screen()  # Ends the loop as the user has ended the game

            profiles_background(0, 0)
            y = 98
            for i in range(1, (len(all_player_data))):
                current_player_data = all_player_data[i]
                if current_player_data[0] != 'USER_EMPTY':  # If it's a valid player line
                    # Displays Button
                    image_button(Profile_Button, Profile_Button_Bright, 150, y, Profile_Button.get_width(),
                                 Profile_Button.get_height(), lambda: load_profile(i))

                    # Displays Profile Icon
                    gameDisplay.blit(Profile_Image_1, (235, (y + 37)))

                    # Displays Username
                    largeText = pygame.font.Font(Base_Font, 60)
                    TextSurf, TextRect = text_objects_white(f"{current_player_data[0]}", largeText)
                    TextRect.center = (677, (y + 117))
                    gameDisplay.blit(TextSurf, TextRect)

                    # Displays Balance
                    balance = current_player_data[2]
                    if float(current_player_data[2]) < 10000:
                        TextSurf, TextRect = text_objects_red(f"${current_player_data[2]}", largeText)
                    else:
                        TextSurf, TextRect = text_objects_green(f"${current_player_data[2]}", largeText)
                    TextRect.center = (1148, (y + 117))
                    gameDisplay.blit(TextSurf, TextRect)

                    # Displays seperator '.'
                    largeText = pygame.font.Font(Base_Font, 80)
                    TextSurf, TextRect = text_objects_white(".", largeText)
                    TextRect.center = (936, (y + 96))
                    gameDisplay.blit(TextSurf, TextRect)


                else:
                    # button(f"TEST", 800, y, 200, 200, pink, bright_pink, lambda: new_user(i))
                    # Displays button
                    image_button(Profile_Button, Profile_Button_Bright, 150, y, Profile_Button.get_width(),
                                 Profile_Button.get_height(), lambda: new_user(i))

                    # Displays Text
                    largeText = pygame.font.Font(Base_Font, 60)
                    TextSurf, TextRect = text_objects_white("CREATE NEW PROFILE", largeText)
                    TextRect.center = (800, (y + 117))
                    gameDisplay.blit(TextSurf, TextRect)

                y += 289

            pygame.display.update()
            clock.tick(60)


def settings_screen():  # The settings screen
    running = True

    CC = CommonCode(gameDisplay)
    CC.loading_screen()

    while running:
        # Pygame Quit Function
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        settings_background(0, 0)

        image_button(Back_Button_Image, Back_Button_Image_Bright, 1449, 31,
                     Back_Button_Image.get_width(),
                     Back_Button_Image.get_height(), exit_screen)
        image_button(Delete_Profile_Image, Delete_Profile_Image_Bright, 386, 387,
                     Delete_Profile_Image.get_width(),
                     Delete_Profile_Image.get_height(), delete_profile)

        pygame.display.update()
        clock.tick(60)


# The start game screen
def game_selection_screen():
    intro = True

    while intro:
        # Pygame Quit Function
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        game_selection_background(0, 0)

        # Creates the buttons for each game + settings
        image_button(Slots_Button, Slots_Button_Bright, 150, 201, Slots_Button.get_width(), Slots_Button.get_height(),
                     slot_game)
        image_button(Keno_Button, Keno_Button_Bright, 851, 201, Keno_Button.get_width(), Keno_Button.get_height(),
                     keno_game)
        image_button(Crash_Button, Crash_Button_Bright, 150, 605, Crash_Button.get_width(), Crash_Button.get_height(),
                     crash_game)
        image_button(Mines_Button, Mines_Button_Bright, 851, 605, Mines_Button.get_width(), Mines_Button.get_height(),
                     mine_game)
        image_button(Settings_Button, Settings_Button_Bright, 749, 500, Settings_Button.get_width(),
                     Settings_Button.get_height(), settings_screen)
        image_button(Back_Button_Image, Back_Button_Image_Bright, 1449, 31,
                     Back_Button_Image.get_width(),
                     Back_Button_Image.get_height(), profile_selection_screen)

        display_info()

        pygame.display.update()
        clock.tick(60)


def exit_screen():  # Loading screen to block "double-click"
    CC = CommonCode(gameDisplay)
    CC.loading_screen()
    game_selection_screen()


# Checks to see if the current game has been exited, if so, display loading screen
# Ensures double-click doesn't occur
def check_for_exit(m):
    if not m.running:
        exit_screen()


# Calls the Slot Game (specifically MainSlotGame.py)
def slot_game():
    m = SlotsGame(gameDisplay)
    m.run()
    check_for_exit(m)


# Calls the Keno Game (specifically MainKenoGame.py)
def keno_game():
    time.sleep(0.1)
    m = KenoGame(gameDisplay)
    m.run()
    check_for_exit(m)


# Calls the Crash Game (specifically MainCrashGame.py)
def crash_game():
    m = CrashGame(gameDisplay)
    m.run()
    check_for_exit(m)


# Calls the Crash Game (specifically MainMineGame.py)
def mine_game():
    m = MineGame(gameDisplay)
    m.run()
    check_for_exit(m)


# Calls the BlackJack Game (specifically MainBlackjackGame.py)
def blackjack_game():
    m = BlackjackGame(gameDisplay)
    m.run()


start_screen()
