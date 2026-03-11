# Import necessary packages
import pygame
import sys
import random
import pygame_textinput

# Import necessary functions from other files
from Settings import *
from commonCode import CommonCode


class CrashGame:
    def __init__(self, gameDip):
        self.running = True
        self.gameDisplay = gameDip
        self.CC = CommonCode(self.gameDisplay)
        self.Back_Button_Image = pygame.image.load(Back_Button)
        self.Back_Button_Image_Bright = pygame.image.load(Back_Button_Bright)
        self.Help_Button_Image = pygame.image.load(Help_Button)
        self.Help_Button_Image_Bright = pygame.image.load(Help_Button_Bright)
        self.set_crash_multiplier = 0
        self.final_multiplier = 0



        self.bet_size = 1.00
        self.current_player_data = []
        self.previous_crash_nums = []  # Used to show user what the previous games would've crashed at

        # Booleans to ensure things happen at certain times during program
        self.currently_playing = False  # Checks whether the game is in session
        self.crash_on_start = False  # Checks whether the game crashed on 1x
        self.user_end_game = False  # Checks whether the user ended the game (cashed out)
        self.display_end_message_boolean = False  # Checks whether a game has ended (so it can display final multiplier)

    def exitGame(self):
        self.running = False

    def background_title(self, x, y):
        Background = pygame.image.load(Crash_Background_Image)
        self.gameDisplay.blit(Background, (x, y))

    def generate_crash_multiplier(self):  # Generates the number to crash at
        self.crash_on_start = False  # Boolean for if it crashes on 1
        x = random.randint(1, 100)  # Select random number from 1-100

        if x <= 3:  # Ensures that there is a 3% chance of it crashing straight away
            self.crash_on_start = True
            print("Crashed at 1")

        else:
            divisor = random.random()  # Gets a random decimal from (0,1)
            # Divides 1 by the int to get a whole number rounded to 2 decimals places
            self.set_crash_multiplier = round((1 / divisor), 2)
            print(f"Crashed at {self.set_crash_multiplier}")

        # self.set_crash_multiplier = 1  # (For testing)

    def display_current_multiplier(self, current_num):

        # Blit over a square to make it look hid previous sprites
        pygame.draw.rect(self.gameDisplay, backdrop_purple, (813, 316, 500, 500))

        # Displays current_multiplier
        largeText = pygame.font.Font(Base_Font, 163)
        n = str(current_num)[::-1].find('.')  # Finds number of integers after decimal point
        # e.g. To stop the screen from displaying "1.1" and instead "1.10"
        if int(n) == 1:
            TextSurf, TextRect = text_objects_white(f"{current_num}0x", largeText)
        elif int(n) == -1:  # This is for '1', which has no integers after decimal point
            TextSurf, TextRect = text_objects_white(f"{current_num}.00x", largeText)
        else:
            TextSurf, TextRect = text_objects_white(f"{current_num}x", largeText)
        TextRect.center = (1065, 477)
        self.gameDisplay.blit(TextSurf, TextRect)

        # Displays 'Current Payout' text
        largeText = pygame.font.Font(Base_Font, 40)
        TextSurf, TextRect = text_objects_grey(f"Current Payout", largeText)
        TextRect.center = (1065, 587)
        self.gameDisplay.blit(TextSurf, TextRect)

        # Displays current cash-out amount
        Cash_Out_Amount = round((current_num * self.bet_size), 2)
        largeText = pygame.font.Font(Base_Font, 50)
        n_2 = str(Cash_Out_Amount)[::-1].find('.')  # Finds number of integers after decimal point
        # e.g. To stop the screen from displaying "1.1" and instead "1.10"
        if int(n_2) == 1:
            TextSurf, TextRect = text_objects_green(f"+ ${Cash_Out_Amount}0", largeText)
        else:
            TextSurf, TextRect = text_objects_green(f"+ ${Cash_Out_Amount}", largeText)
        TextRect.center = (1065, 666)
        self.gameDisplay.blit(TextSurf, TextRect)

    def display_end_message(self):
        if self.display_end_message_boolean:  # Checks whether it should display end message
            if self.user_end_game:
                largeText = pygame.font.Font(Base_Font, 163)
                n = str(self.final_multiplier)[::-1].find('.')  # Finds number of integers after decimal point
                # e.g. To stop the screen from displaying "1.1" and instead "1.10"
                if int(n) == 1:
                    TextSurf, TextRect = text_objects_green(f"{self.final_multiplier}0x", largeText)
                else:
                    TextSurf, TextRect = text_objects_green(f"{self.final_multiplier}x", largeText)
                TextRect.center = (1065, 477)
                self.gameDisplay.blit(TextSurf, TextRect)

                largeText = pygame.font.Font(Base_Font, 40)
                TextSurf, TextRect = text_objects_green(f"Cashed out at:", largeText)
                TextRect.center = (1065, 587)
                self.gameDisplay.blit(TextSurf, TextRect)

                Cash_Out_Amount = round((self.final_multiplier * self.bet_size), 2)
                largeText = pygame.font.Font(Base_Font, 50)
                n_2 = str(Cash_Out_Amount)[::-1].find('.')  # Finds number of integers after decimal point
                # e.g. To stop the screen from displaying "1.1" and instead "1.10"
                if int(n_2) == 1:
                    TextSurf, TextRect = text_objects_green(f"+ ${Cash_Out_Amount}0", largeText)
                else:
                    TextSurf, TextRect = text_objects_green(f"+ ${Cash_Out_Amount}", largeText)
                TextRect.center = (1065, 666)
                self.gameDisplay.blit(TextSurf, TextRect)

            else:
                largeText = pygame.font.Font(Base_Font, 163)
                n = str(self.final_multiplier)[::-1].find('.')  # Finds number of integers after decimal point
                # e.g. To stop the screen from displaying "1.1" and instead "1.10"
                if int(n) == 1:
                    TextSurf, TextRect = text_objects_red(f"{self.final_multiplier}0x", largeText)
                elif int(n) == -1:  # This is for '1', which has no integers after decimal point
                    TextSurf, TextRect = text_objects_red(f"{self.final_multiplier}.00x", largeText)
                else:
                    TextSurf, TextRect = text_objects_red(f"{self.final_multiplier}x", largeText)
                TextRect.center = (1065, 477)
                self.gameDisplay.blit(TextSurf, TextRect)

                largeText = pygame.font.Font(Base_Font, 40)
                TextSurf, TextRect = text_objects_red(f"Crashed!", largeText)
                TextRect.center = (1065, 587)
                self.gameDisplay.blit(TextSurf, TextRect)

    def display_previous_crash_nums(self):
        x = 776
        y = 912

        for i in self.previous_crash_nums:
            largeText = pygame.font.Font(Base_Font, 24)
            if int(i) < 2:
                TextSurf, TextRect = text_objects_red(f"{i}x", largeText)
            elif int(i) == 0:
                TextSurf, TextRect = text_objects_red(f"1.00x", largeText)
            else:
                TextSurf, TextRect = text_objects_green(f"{i}x", largeText)
            TextRect.center = (x, y)
            self.gameDisplay.blit(TextSurf, TextRect)
            x += 100

    def play_crash_game(self):
        tick_rate = 10  # Sets initial speed at 10 ticks per second
        self.display_end_message_boolean = False  # Tells software to not display end message
        self.currently_playing = True  # Tells software that a game is in session
        self.user_end_game = False  # Tells software that the user hasn't ended the game
        self.generate_crash_multiplier()  # Generates the number to crash out
        current_num = 1
        rocket_gif_counter = 0

        # Runs the loop whilst the current number hasn't reached the crash number, whilst it is currently playing and
        # whilst the user hasn't ended the game (by hitting space bar)
        while current_num < self.set_crash_multiplier and self.currently_playing == True and self.user_end_game == False:

            self.display_current_multiplier(current_num)
            current_num += 0.01  # Increases the number by 0.01 with every tick
            current_num = float(current_num)
            current_num = round(current_num, 2)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:  # If the space bar is clicked
                        self.user_end_game = True  # Ends the loop as the user has ended the game

            if current_num >= 1.50:
                tick_rate = 13

            elif current_num >= 2.50:
                tick_rate = 25

            elif current_num >= 3.50:
                tick_rate = 35

            elif current_num >= 5:
                tick_rate = 60

            pygame.display.update()
            # The tick determines how fast the loop goes (subsequently how fast the number is updated)
            pygame.time.Clock().tick(tick_rate)

        # Used to show user what the previous games would've crashed at
        self.previous_crash_nums.append(self.set_crash_multiplier)
        if len(self.previous_crash_nums) > 7:  # If there are more crash nums than game can display
            self.previous_crash_nums.remove(self.previous_crash_nums[0])  # Remove "oldest" crash_number

        print(self.previous_crash_nums)

        self.final_multiplier = current_num  # Sets the number at which the user ended the game
        self.display_end_message_boolean = True  # Tells the software to display end message
        self.currently_playing = False  # Tells the software that it is no longer running the loop
        self.update_wallet(self.current_player_data)
        print(self.final_multiplier)

    def display_info(self):
        self.current_player_data = self.CC.get_current_player_data()

        largeText = pygame.font.Font(Base_Font, 50)
        TextSurf, TextRect = text_objects_white(f"${self.current_player_data[2]}", largeText)
        TextRect.center = (800, 72)
        self.gameDisplay.blit(TextSurf, TextRect)

    def update_wallet(self, current_player_data):
        players = []
        # Works out money_won
        if self.user_end_game:
            money_won = self.bet_size * self.final_multiplier

        else:
            money_won = 0

        user_balance = float(current_player_data[2])  # Get the balance from data and make it an float
        user_balance += money_won - self.bet_size  # Add winnings to balance and subtract wager
        user_balance = round(user_balance, 2)
        print(user_balance)

        players = self.CC.load_all_user_data()
        key = self.CC.get_current_player_key(players)
        self.current_player_data = self.CC.get_current_player_data()

        self.current_player_data[2] = str(user_balance)  # Replace old balance with new
        if user_balance < self.bet_size:
            self.bet_size = user_balance

        f = open('User_Data.txt', 'w')
        players[key] = self.current_player_data
        for line in players:
            f.write(' '.join(line))
            f.write("\n")
        # f.write(' '.join(players))  # Write new data_set in file (permanently saves the data)
        f.close()

    def help_screen(self):  # This is here because of how pygame buttons work
        self.CC.help_screen(Crash_Help_Background)

    def run(self):

        self.start_time = pygame.time.get_ticks()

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
                            if int(textinput.value) <= float(self.current_player_data[2]) and int(textinput.value) <= 1000:
                                textinput.value = textinput.value.strip()
                                self.bet_size = int(textinput.value)
                                self.play_crash_game()
                            else:
                                textinput.value = textinput.value.strip()


            self.background_title(0, 0)

            self.CC.image_button(self.Back_Button_Image, self.Back_Button_Image_Bright, 1449, 31,
                                 self.Back_Button_Image.get_width(),
                                 self.Back_Button_Image.get_height(), self.exitGame)

            self.display_end_message()
            self.display_previous_crash_nums()
            self.gameDisplay.blit(textinput.surface, (190, 268))
            self.display_info()

            self.CC.image_button(self.Help_Button_Image, self.Help_Button_Image_Bright, 34, 21,
                                 self.Help_Button_Image.get_width(),
                                 self.Help_Button_Image.get_height(), self.help_screen)

            pygame.display.update()
            pygame.time.Clock().tick(FPS)


if __name__ == "__MainCrashGame__":
    game = Game()
    game.run()
