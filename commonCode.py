import pygame
# File that contains functions that are common across several or all files in program
# Makes code more efficient
from Settings import *

class CommonCode:
    def __init__(self, gameDip):
        self.gameDisplay = gameDip
        self.Loading_Screen_Background = pygame.image.load(Loading_Screen_Image)
        self.clock = pygame.time.Clock()

    def loading_screen_background(self, x, y):
        self.gameDisplay.blit(self.Loading_Screen_Background, (x, y))

    # Create the button function that uses images as buttons
    def image_button(self, img, img_highlighted, x, y, w, h, action=None):
        mouse = pygame.mouse.get_pos()  # Get the current position of the mouse
        click = pygame.mouse.get_pressed()  # If the mouse is pressed
        # print(click)
        if x + w > mouse[0] > x and y + h > mouse[1] > y:  # If the user hovers over the button
            self.gameDisplay.blit(img_highlighted, (x, y))  # Change the image of the button (to a brighter one)
            if click[0] == 1 and action is not None:  # If the user clicks the button
                action()  # Call the function that you want the button to carry out
        else:
            self.gameDisplay.blit(img, (x, y))

    def load_all_user_data(self):  # Function that loads user_data and puts into a readable list for the code
        f = open('User_Data.txt', 'r')  # Opens the data txt file
        players = []  # Creates an empty array, ready to store player data

        Lines = f.readlines()  # Reads all lines in the txt file

        # Strips the newline character
        for line in Lines:  # For each line in the txt file
            line = line.split()  # Split each line
            players.append(line)  # Append each line as a separate array, in the players array, creating a 2d array

        return players

    def get_current_player_key(self, players):
        # Find which user is currently playing by checking the first line of the txt file (first array in players)
        key = players[0]
        key = int(key[0])

        return key

    def get_current_player_data(self):
        # Gets the user info by checking the first line to see which user is currently playing
        players = self.load_all_user_data()  # get all player data
        key = self.get_current_player_key(players)  # get the current profile key
        current_player_data = players[key] # get the current profile info

        return current_player_data

    def loading_screen(self):
        # Pygame's click function count's to many clicks, so as a solution/fix, a short loading screen will be shown to
        # the user so that a button on the next screen isn't immediately clicked
        # I tried to work around this by not using buttons in as many places as possible (e.g. spacebar to start),
        # however, there are some spots where this won't work (e.g. back buttons in the same place on both screens)
        loading = True

        while loading:
            # Pygame Quit Function
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

            count = 0

            while count < 4:  # Sets how fast the loading screen is
                self.loading_screen_background(0, 0)

                pygame.display.update()
                self.clock.tick(10)

                count += 1

            loading = False

    def grab(self, x, y, w, h):
        # Grab a part of the screen
        # get the dimension of the surface
        rect = pygame.Rect(x, y, w, h)
        # copy the part of the screen
        sub = self.gameDisplay.subsurface(rect)
        # create another surface with dimensions
        # This is done to unlock the screen surface
        # Unlock screen surface here:
        screenshot = pygame.Surface((w, h))
        screenshot.blit(sub, (0, 0))
        return screenshot

    def help_screen(self, background_image):  # Displays the help screen for each game
        screenshot = self.grab(0, 0, 1600, 1000)  # Grab a screenshot of the screen

        running = True

        while running:

            events = pygame.event.get()

            # Pygame Quit Function
            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:  # If the space bar is clicked
                        running = False

            self.gameDisplay.blit(screenshot, (0, 0))
            Background = pygame.image.load(background_image)
            self.gameDisplay.blit(Background, (0, 0))

            pygame.display.update()
            pygame.time.Clock().tick(FPS)

    def check_if_num(self, value):  # Stops game from crashing if non int is entered

        string = str(value)
        string = string.replace(" ", "")

        if string.isdigit():
            is_int = True  # True means it is an int
        else:
            is_int = False  # False means it is not an int

        return is_int






