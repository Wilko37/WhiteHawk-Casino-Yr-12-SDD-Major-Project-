# Import necessary packages
import pygame
import sys
import random
import pygame_textinput

# Import necessary functions from other files
from Settings import *
from commonCode import CommonCode


class MineGame:
    def __init__(self, gameDip):
        self.running = True
        self.gameDisplay = gameDip
        self.CC = CommonCode(self.gameDisplay)

        self.bet_size = 1.00
        self.current_player_data = []

        self.no_mines = 1
        self.multiplier = 0
        self.mine_tile_nums = []  # List to store which tiles are going to be the mines
        self.is_game_playing = False  # Boolean to see if game is currently in progress
        self.bomb_been_pressed = False  # Boolean to see if a bomb has been pressed
        self.no_tiles_uncovered = 0  # Tells the game how many tiles the user has uncovered (for generating multiplier)
        self.tiles_clicked_list = []  # Used to see if the tile has already been clicked
        self.blit_star_tiles_dict = {}  # Tells the game where to blit star tiles
        self.blit_bomb_tile = []  # Tells the game where to blit bomb tile
        self.played_one_game = False  # Has one game been played yet?
        self.user_end_game = False  # Did the user cash out?
        self.start_button_clicked = False  # Did the user cash out?

        # Images
        self.Back_Button_Image = pygame.image.load(Back_Button)
        self.Back_Button_Image_Bright = pygame.image.load(Back_Button_Bright)
        self.Help_Button_Image = pygame.image.load(Help_Button)
        self.Help_Button_Image_Bright = pygame.image.load(Help_Button_Bright)
        self.star_img = pygame.image.load("images/Mine_Sprites/mine_button_win.png")
        self.star_img_dim = pygame.image.load("images/Mine_Sprites/mine_button_win_DIM.png")
        self.bomb_img = pygame.image.load("images/Mine_Sprites/mine_button_bomb.png")
        self.bomb_img_DIM = pygame.image.load("images/Mine_Sprites/mine_button_bomb_DIM.png")
        self.base_square_img = pygame.image.load("images/Mine_Sprites/mine_button_base.png")
        self.base_square_bright_img = pygame.image.load("images/Mine_Sprites/mine_button_base_BRIGHT.png")
        self.mine_grid_backdrop = pygame.image.load("images/Mine_Sprites/mines_grid_backdrop.png")
        self.cash_out_button = pygame.image.load("images/Mine_Sprites/cash_out_button.png")
        self.cash_out_button_bright = pygame.image.load("images/Mine_Sprites/cash_out_button_BRIGHT.png")
        self.click_message = pygame.image.load("images/Mine_Sprites/click_message.png")

        self.mine_button_1 = pygame.image.load("images/Mine_Sprites/mine_button_1.png")
        self.mine_button_1_bright = pygame.image.load("images/Mine_Sprites/mine_button_1_bright.png")
        self.mine_button_3 = pygame.image.load("images/Mine_Sprites/mine_button_3.png")
        self.mine_button_3_bright = pygame.image.load("images/Mine_Sprites/mine_button_3_bright.png")
        self.mine_button_5 = pygame.image.load("images/Mine_Sprites/mine_button_5.png")
        self.mine_button_5_bright = pygame.image.load("images/Mine_Sprites/mine_button_5_bright.png")
        self.mine_button_10 = pygame.image.load("images/Mine_Sprites/mine_button_10.png")
        self.mine_button_10_bright = pygame.image.load("images/Mine_Sprites/mine_button_10_bright.png")

    def exitGame(self):
        self.running = False

    def background_title(self, x, y):
        Background = pygame.image.load(Mines_Background_Image)
        self.gameDisplay.blit(Background, (x, y))

    # Generates the multiplier/payout based on the no. mines and no. spaces uncovered by user
    def generate_current_multiplier(self, no_mines, no_tiles_uncovered):
        count = 1
        odds = 1
        no_tiles = 25
        # Loop repeats to generate multiplier for each time a tile is uncovered.
        while count <= no_tiles_uncovered:
            # print(no_mines)
            #  print(no_tiles_uncovered)
            x = ((no_tiles - no_mines) / no_tiles)  # Generates multiplier for one tile
            odds = odds * x  # Multiples it to generate P(Winning)
            # This is here for the next time the loop repeats, as it will ensure the correct multiplier is calculated
            no_tiles -= 1
            count += 1

        final_multiplier = round((0.97 * (1 / odds)), 2)

        print(final_multiplier)
        return final_multiplier

    def gen_tile_board(self):  # Generates the tile board that allows user to play game (pick different tiles)
        x_val = 726
        y_val = 249

        for i in range(1, 26):
            self.CC.image_button(self.base_square_img, self.base_square_bright_img, x_val, y_val,
                                 self.base_square_img.get_width(), self.base_square_img.get_height(),
                                 lambda: self.check_for_win(i, x_val, y_val))
            x_val += 140
            if x_val > 1286:
                x_val = 726
                y_val += 140

    def gen_start_tile_board(self):
        x_val = 726
        y_val = 249

        for i in range(1, 26):
            self.gameDisplay.blit(self.base_square_img, (x_val, y_val))

            x_val += 140
            if x_val > 1286:
                x_val = 726
                y_val += 140

    def gen_end_board(self):
        # Displays
        x_val = 726
        y_val = 249

        for i in range(1, 26):
            self.gameDisplay.blit(self.star_img_dim, (x_val, y_val))

            x_val += 140
            if x_val > 1286:
                x_val = 726
                y_val += 140
        self.blit_win_tiles()

        for i in self.mine_tile_nums:
            x_val = 726
            y_val = 249
            while i - 5 > 0:
                y_val += 140
                i -= 5
            while i - 1 > 0:
                x_val += 140
                i -= 1

            self.gameDisplay.blit(self.bomb_img_DIM, (x_val, y_val))

        if self.bomb_been_pressed:
            self.gameDisplay.blit(self.bomb_img, (self.blit_bomb_tile[0], self.blit_bomb_tile[1]))

    def gen_no_mine_buttons(self):

        self.CC.image_button(self.mine_button_1, self.mine_button_1_bright, 168, 459, self.mine_button_1.get_width(),
                             self.mine_button_1.get_height(), lambda: self.set_no_mines(1))
        self.CC.image_button(self.mine_button_3, self.mine_button_3_bright, 324, 459, self.mine_button_3.get_width(),
                             self.mine_button_3.get_height(), lambda: self.set_no_mines(3))
        self.CC.image_button(self.mine_button_5, self.mine_button_5_bright, 168, 613, self.mine_button_5.get_width(),
                             self.mine_button_5.get_height(), lambda: self.set_no_mines(5))
        self.CC.image_button(self.mine_button_10, self.mine_button_10_bright, 324, 613, self.mine_button_10.get_width(),
                             self.mine_button_10.get_height(), lambda: self.set_no_mines(10))

    def display_current_no_mines(self):
        if self.no_mines == 1:
            self.gameDisplay.blit(self.mine_button_1_bright, (168, 459))
        elif self.no_mines == 3:
            self.gameDisplay.blit(self.mine_button_3_bright, (324, 459))
        elif self.no_mines == 5:
            self.gameDisplay.blit(self.mine_button_5_bright, (168, 613))
        else:
            self.gameDisplay.blit(self.mine_button_10_bright, (324, 613))

    def set_no_mines(self, i):
        self.no_mines = i

    def display_info(self):

        self.current_player_data = self.CC.get_current_player_data()

        # Balance_String = "Balance: $" + self.current_player_data[2]
        Bet_String = "Wager: $" + str(self.bet_size)
        Mines_String = "No_Mines: " + str(self.no_mines)

        # Displays current balance
        largeText = pygame.font.Font(Base_Font, 50)
        TextSurf, TextRect = text_objects_white(f"${self.current_player_data[2]}", largeText)
        TextRect.center = (800, 72)
        self.gameDisplay.blit(TextSurf, TextRect)

    def display_multiplier(self):
        Multiplier_String = "Multiplier: " + str(self.multiplier)

        # Displays current balance
        largeText = pygame.font.Font(Base_Font, 24)
        TextSurf, TextRect = text_objects_white(f"{Multiplier_String}", largeText)
        TextRect.center = (891, 200)
        self.gameDisplay.blit(TextSurf, TextRect)

    def gen_bomb_tiles(self):  # Generates the tiles that will be bombs
        self.mine_tile_nums = []
        count = 0
        while count < self.no_mines:
            number = random.randint(1, 25)

            if number in self.mine_tile_nums:  # Already have this number so try again
                count = count - 1

            if number not in self.mine_tile_nums:  # Don't have this, so add to list
                self.mine_tile_nums.append(number)

            count += 1

        print(self.mine_tile_nums)

    def check_for_win(self, i, x, y):  # Function that sees if the user has clicked a bomb or not
        if i in self.mine_tile_nums and i not in self.tiles_clicked_list:
            self.blit_bomb_tile = [x, y]  # Blit bomb image
            self.bomb_been_pressed = True  # Bomb has been pressed
            # self.gameDisplay.blit(self.bomb_img, (x, y))
        elif i not in self.mine_tile_nums and i not in self.tiles_clicked_list:
            self.no_tiles_uncovered += 1
            self.multiplier = self.generate_current_multiplier(self.no_mines, self.no_tiles_uncovered)
            self.blit_star_tiles_dict[i] = [x, y]  # Blit star image
            print(self.blit_star_tiles_dict)
            #  self.gameDisplay.blit(self.star_img, (x, y))

        self.tiles_clicked_list.append(i)

    def blit_win_tiles(self):
        for i in self.blit_star_tiles_dict:
            hold_list = self.blit_star_tiles_dict[i]
            self.gameDisplay.blit(self.star_img, (hold_list[0], hold_list[1]))

    def cash_out(self):
        self.user_end_game = True

    def display_click_message(self):
        self.start_button_clicked = True

    def play_mine_game(self):
        screenshot = self.CC.grab(0, 0, 1600, 1000)  # Grab a screenshot of the screen
        self.bomb_been_pressed = False
        self.is_game_playing = True
        self.user_end_game = False
        self.start_button_clicked = False
        self.multiplier = 0
        self.no_tiles_uncovered = 0
        self.tiles_clicked_list = []
        self.blit_star_tiles_dict = {}
        self.gen_bomb_tiles()

        # self.load_user_data()
        # player_data = self.current_player_data[2]

        # if self.bet_size > float():
        # self.bet_size = self.current_player_data

        while self.is_game_playing and self.is_game_playing and self.user_end_game == False:
            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:  # If the space bar is clicked
                        self.cash_out()

            self.gameDisplay.blit(screenshot, (0, 0))  # So it doesn't blit over help_screen

            self.gameDisplay.blit(self.mine_grid_backdrop, (636.1, 151))
            self.gen_tile_board()
            self.played_one_game = True
            if self.bomb_been_pressed == True:
                print("Bomb has been pressed")
                self.is_game_playing = False

            self.blit_win_tiles()
            # print(f"BET SIZE = {self.bet_size}")
            Cash_Out_Amount = round((self.multiplier * self.bet_size), 2)

            largeText = pygame.font.Font(Base_Font, 24)
            TextSurf, TextRect = text_objects_green(f"Cash-Out ${Cash_Out_Amount}", largeText)
            TextRect.center = (1239, 200)
            self.gameDisplay.blit(TextSurf, TextRect)

            # pygame.draw.rect(self.gameDisplay, white, (800, 100, 500, 200))
            self.display_multiplier()

            self.CC.image_button(self.Help_Button_Image, self.Help_Button_Image_Bright, 34, 21,
                                 self.Help_Button_Image.get_width(),
                                 self.Help_Button_Image.get_height(), self.help_screen)

            pygame.display.update()
            pygame.time.Clock().tick(FPS)

        self.is_game_playing = False  # Tells the software that it is no longer running the loop
        self.update_wallet(self.current_player_data)

    def update_wallet(self, current_player_data):
        players = []
        # Works out money_won
        if self.user_end_game:
            money_won = self.bet_size * self.multiplier

        else:
            money_won = 0

        user_balance = float(current_player_data[2])  # Get the balance from data and make it an float
        user_balance += money_won - self.bet_size  # Add winnings to balance and subtract wager
        user_balance = round(user_balance, 2)
        print(user_balance)

        f = open('User_Data.txt', 'r')

        Lines = f.readlines()

        # Strips the newline character
        for line in Lines:
            line = line.split()
            players.append(line)

        f.close()

        key = players[0]
        key = int(key[0])
        self.current_player_data = players[key]

        self.current_player_data[2] = str(user_balance)  # Replace old balance with new
        if user_balance < self.bet_size:
            self.bet_size = user_balance

        f = open('User_Data.txt', 'w')
        players[key] = self.current_player_data
        print(f"MINES: {players}")
        for line in players:
            f.write(' '.join(line))
            f.write("\n")
        # f.write(' '.join(players))  # Write new data_set in file (permanently saves the data)
        f.close()

    def help_screen(self):  # This is here because of how pygame buttons work
        self.CC.help_screen(Mines_Help_Background)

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
                            if int(textinput.value) <= float(self.current_player_data[2]) and int(textinput.value) <= 1000:
                                self.bet_size = int(textinput.value)
                                self.play_mine_game()
                            else:
                                print("cant afford/over max bet")
                        else:
                            print("Not a number")

            self.background_title(0, 0)

            self.CC.image_button(self.Back_Button_Image, self.Back_Button_Image_Bright, 1449, 31,
                                 self.Back_Button_Image.get_width(),
                                 self.Back_Button_Image.get_height(), self.exitGame)

            # self.gen_tile_board()
            self.gen_no_mine_buttons()
            self.display_current_no_mines()
            self.gameDisplay.blit(textinput.surface, (190, 268))
            self.display_info()

            if not self.played_one_game:
                self.gen_start_tile_board()

            if self.played_one_game and self.is_game_playing == False:
                self.gen_end_board()

            self.CC.image_button(self.Help_Button_Image, self.Help_Button_Image_Bright, 34, 21,
                                 self.Help_Button_Image.get_width(),
                                 self.Help_Button_Image.get_height(), self.help_screen)

            pygame.display.update()
            pygame.time.Clock().tick(FPS)


if __name__ == "__MainMineGame__":
    game = Game()
    game.run()
