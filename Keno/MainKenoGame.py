# Import necessary packages
import pygame
import sys
import pygame_textinput

# Import necessary functions from other files
from Settings import *
from Keno.KenoOdds import *
from Keno.KenoWinFunction import KenoWin
# TODO CHANGE WHEN YOU HAVE UNIVERSAL WALLET
from SlotsGame.player import Player
from commonCode import CommonCode


class KenoGame:
    def __init__(self, gameDip):

        self.running = True
        self.gameDisplay = gameDip
        self.CC = CommonCode(self.gameDisplay)
        self.Back_Button_Image = pygame.image.load(Back_Button)
        self.Back_Button_Image_Bright = pygame.image.load(Back_Button_Bright)
        self.KenoWin = KenoWin()
        self.current_player_data = []
        self.played_one_game = False  # Checks to see if at least one game has been played

        # TODO MAY HAVE TO CHANGE BECAUSE OF UNIVERSAL WALLET
        self.currPlayer = Player()
        self.player_data = self.currPlayer.get_data()
        self.bet_size = 1.00

        self.hit_square = pygame.image.load("images/Keno_Sprites/hit_square.png")
        self.Help_Button_Image = pygame.image.load(Help_Button)
        self.Help_Button_Image_Bright = pygame.image.load(Help_Button_Bright)

    def exitGame(self):
        self.running = False

    def background_title(self, x, y):
        Background = pygame.image.load(Keno_Background_Image)
        self.gameDisplay.blit(Background, (x, y))

    def button(self, msg, x, y, w, h, ic, ac, action=None):
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()
        # print(click)
        if x + w > mouse[0] > x and y + h > mouse[1] > y:
            pygame.draw.rect(self.gameDisplay, ac, (x, y, w, h))
            if click[0] == 1 and action is not None:
                action()
        else:
            pygame.draw.rect(self.gameDisplay, ic, (x, y, w, h))
        smallText = pygame.font.Font(Base_Font, 24)
        textSurf, textRect = text_objects_white(msg, smallText)
        textRect.center = ((x + (w / 2)), (y + (h / 2)))
        self.gameDisplay.blit(textSurf, textRect)

    def chosen_numbers(self, i):  # Creates the list of numbers that the user has selected

        # If there aren't already 10 numbers selected by the user (the max number allowed), and that number is not
        # already in the list, and that number is a 2-digit number (this last part was added to stop a glitch that tried
        # to add some random string to the list)
        if len(self.KenoWin.user_num_list) < 10 and i not in self.KenoWin.user_num_list and len(str(i)) <= 2:
            self.KenoWin.user_num_list.append(i)

        # elif i in self.num_list:
        # self.num_list.remove(i)

        return self.KenoWin.user_num_list

    def remove_chosen_numbers(self, num):  # Removes the numbers from the list
        self.KenoWin.user_num_list.remove(num)

    def display_chosen_nums(self):  # Displays the list of numbers that the user has selected
        x = 713

        for num in self.KenoWin.user_num_list:
            # create and display buttons for chosen user nums
            self.button(f"{num}", x, 873, 54, 80, purple, bright_purple, lambda: self.remove_chosen_numbers(num))
            x += 54

    def display_odds(self):
        y = 468
        # Gets the correct odds list for the amount of numbers the user has selected
        odds_list = f"odds_{len(self.KenoWin.user_num_list)}"
        # print(odds_list)

        # Displays the pays on the screen
        if len(self.KenoWin.user_num_list) > 0:
            for i in eval(odds_list):  # Eval executes a string as Python code
                largeText = pygame.font.Font(Base_Font, 28)
                TextSurf, TextRect = text_objects_white(f"{i}", largeText)
                TextRect.center = (209, y)
                self.gameDisplay.blit(TextSurf, TextRect)

                # Find out how much the estimated payout is for each odds
                payout = (eval(odds_list)[i]) * self.bet_size

                TextSurf, TextRect = text_objects_white(f"${payout}", largeText)
                TextRect.center = (420, y)
                self.gameDisplay.blit(TextSurf, TextRect)
                y += 70

    def button_gen(self):  # Generates the number board to allow the player to pick their numbers
        x_val = 669
        y_val = 297

        for i in range(1, 81):
            # Create and display the number grid
            self.button(f"{i}", x_val, y_val, 63, 63, blue, bright_blue, lambda: self.chosen_numbers(i))
            x_val += 63
            if x_val > 1236:
                x_val = 669
                y_val += 63

    def display_info(self):

        self.current_player_data = self.CC.get_current_player_data()

        largeText = pygame.font.Font(Base_Font, 50)
        TextSurf, TextRect = text_objects_white(f"${self.current_player_data[2]}", largeText)
        TextRect.center = (800, 72)
        self.gameDisplay.blit(TextSurf, TextRect)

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

    def animate_generated_nums(self):
        x_final = 1436
        y = 270
        speed = 20  # Determines the speed of the numbers (higher = faster)

        if self.KenoWin.game_playing:  # Is in place to stop it for looping with each tick

            self.played_one_game = True

            for num in self.KenoWin.generated_num_list:  # For every number generated (there are 20)
                x = 1616
                screenshot = self.grab(0, 0, 1600, 1000)  # Grab a screenshot of the screen

                largeText = pygame.font.Font(Base_Font, 40)
                TextSurf, TextRect = text_objects_white(f"{num}", largeText)
                TextRect.center = (x, y)
                self.gameDisplay.blit(TextSurf, TextRect)

                while x > x_final:  # While the number text isn't in its final spot
                    x -= speed
                    TextRect.center = (x, y)
                    # Rect the screenshot every frame to make it look like an animation
                    self.gameDisplay.blit(screenshot, (0, 0))
                    self.gameDisplay.blit(TextSurf, TextRect)

                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            sys.exit()
                            quit()

                    pygame.display.update()
                    pygame.time.Clock().tick(FPS)

                # print("X loop done")
                self.gameDisplay.blit(TextSurf, TextRect)
                y += 64  # Change the spacing between each number
                if y > 846:
                    x_final = 1516
                    y = 270

        self.KenoWin.game_playing = False

    def display_generated_nums(self):
        x = 1436
        y = 270
        if not self.KenoWin.game_playing:  # If it is not currently animating
            for num in self.KenoWin.generated_num_list:  # For every number generated (there are 20)

                if num in self.chosen_numbers(self):  # If the number is a hit, highlight it with a green box
                    # pygame.draw.rect(self.gameDisplay, green, (1375, (y - 25), 50, 50))
                    self.gameDisplay.blit(self.hit_square, (x - 34, y - 24))
                    # print("Yep in list")

                largeText = pygame.font.Font(Base_Font, 40)
                TextSurf, TextRect = text_objects_white(f"{num}", largeText)
                TextRect.center = (x, y)
                self.gameDisplay.blit(TextSurf, TextRect)
                y += 64

                if y > 846:
                    x = 1516
                    y = 270

    def display_if_won(self):
        if self.played_one_game:  # So it doesn't display "You lost" when you haven't even played one game
            if self.KenoWin.money_won != 0:
                largeText = pygame.font.Font(Base_Font, 40)
                TextSurf, TextRect = text_objects_green(f"Win: ${self.KenoWin.money_won}", largeText)
                TextRect.center = (984, 225)
                self.gameDisplay.blit(TextSurf, TextRect)

            else:
                largeText = pygame.font.Font(Base_Font, 40)
                TextSurf, TextRect = text_objects_red(f"You Lost...", largeText)
                TextRect.center = (984, 225)
                self.gameDisplay.blit(TextSurf, TextRect)

    def help_screen(self):  # This is here because of how pygame buttons work
        self.CC.help_screen(Keno_Help_Background)

    def run(self):

        textinput = pygame_textinput.TextInputVisualizer()  # Initialize pygame text input

        while self.running:

            events = pygame.event.get()
            # Text Input
            # Feed it with events every frame
            textinput.update(events)

            # Pygame Quit Function
            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:  # If the space bar is clicked
                        textinput.value = textinput.value.strip()
                        is_int = self.CC.check_if_num(textinput.value)  # Checks to see if textinput.value is a number
                        if is_int:  # If it is a number then...
                            if textinput.value == ' ':
                                textinput.value = '0'
                            if int(textinput.value) <= float(self.current_player_data[2]) and int(
                                    textinput.value) <= 1000:
                                textinput.value = textinput.value.strip()
                                self.bet_size = int(textinput.value)
                                if len(self.KenoWin.user_num_list) > 0:
                                    self.KenoWin.play_game(len(self.KenoWin.user_num_list), self.current_player_data,
                                                           self.bet_size)

            self.background_title(0, 0)

            self.CC.image_button(self.Back_Button_Image, self.Back_Button_Image_Bright, 1449, 31,
                                 self.Back_Button_Image.get_width(),
                                 self.Back_Button_Image.get_height(), self.exitGame)

            # Calls all necessary functions for Keno game when the game is not being played
            self.button_gen()
            self.display_chosen_nums()
            self.display_odds()
            self.display_info()
            self.animate_generated_nums()
            self.display_generated_nums()
            self.display_if_won()

            self.gameDisplay.blit(textinput.surface, (190, 268))

            self.CC.image_button(self.Help_Button_Image, self.Help_Button_Image_Bright, 34, 21,
                                 self.Help_Button_Image.get_width(),
                                 self.Help_Button_Image.get_height(), self.help_screen)

            pygame.display.update()
            pygame.time.Clock().tick(FPS)


if __name__ == "__MainKenoGame__":
    game = Game()
    game.run()
