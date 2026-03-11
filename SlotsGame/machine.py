from SlotsGame.reel import *
from Settings import *
from SlotsGame.reel import *
from SlotsGame.wins import *
from SlotsGame.player import Player
from SlotsGame.ui import UI
import pygame


class Machine:
    def __init__(self):
        self.display_surface = pygame.display.get_surface()
        self.machine_balance = self.load_user_data()  # Sets machine's starting money
        self.current_player_data = []  # Empty array for current player data
        self.reel_index = 0
        self.reel_list = {}
        self.can_toggle = True  # Can the game be played?
        self.spinning = False  # Is the game currently spinning?
        self.can_animate = False  # Should the game be animated?
        self.win_animation_ongoing = False  # Is the win_animation currently playing?

        # Results
        self.prev_result = {0: None, 1: None, 2: None, 3: None, 4: None}  # Set the previous results
        self.spin_result = {0: None, 1: None, 2: None, 3: None, 4: None}  # Set the current results

        self.spawn_reels()
        self.currPlayer = Player()
        self.ui = UI(self.currPlayer)

    def cooldowns(self):  # Ensures that the player can't spin whilst the machine is already spinning
        for reel in self.reel_list:
            if self.reel_list[reel].reel_is_spinning:
                self.can_toggle = False
                self.spinning = True

        if not self.can_toggle and [self.reel_list[reel].reel_is_spinning for reel in self.reel_list].count(False) == 5:
            # If the player can't spin the reel but none of the reels are spinning (that's why == 5), then the
            # function changes it so the player can spin
            self.can_toggle = True
            self.spin_result = self.get_result()

            if self.check_wins(self.spin_result):
                self.win_data = self.check_wins(self.spin_result)
                # TODO Play the win sound
                # self.play_win_sound(self.win_data)
                self.pay_player(self.win_data, self.currPlayer)
                self.win_animation_ongoing = True
                self.ui.win_text_angle = random.randint(-4, 4)

    def input(self):
        keys = pygame.key.get_pressed()
        # Checks for space key, ability to toggle spin, and balance to cover bet size
        if keys[pygame.K_SPACE] and self.can_toggle and self.currPlayer.balance >= self.currPlayer.bet_size\
                and 0 < self.currPlayer.bet_size <= 1000:
            self.toggle_spinning()
            self.spin_time = pygame.time.get_ticks()
            self.currPlayer.place_bet()
            self.machine_balance += self.currPlayer.bet_size
            self.currPlayer.last_payout = None


    def draw_reels(self, delta_time):  # Creates the animation on the screen
        for reel in self.reel_list:
            self.reel_list[reel].animate(delta_time)

    def spawn_reels(self):
        if not self.reel_list:
            x_topleft, y_topleft = 10, -300  # Defines where to the first symbol
        while self.reel_index < 5:
            if self.reel_index > 0:
                # Defines where to spawn each symbol for each row
                x_topleft, y_topleft = x_topleft + (300 + x_offset), y_topleft

            self.reel_list[self.reel_index] = Reel((x_topleft, y_topleft))  # Need to create reel class
            self.reel_index += 1

    def toggle_spinning(self):
        if self.can_toggle:
            self.spin_time = pygame.time.get_ticks()  # Gets current time when the spin is taking place
            self.spinning = not self.spinning  # Set spinning to the opposite of what it was
            self.can_toggle = False

            for reel in self.reel_list:
                self.reel_list[reel].start_spin(int(reel) * 200)  # (200 ms is the delay for each reel)
                # TODO make spin play sound
                self.win_animation_ongoing = False

    def get_result(self):
        for reel in self.reel_list:
            self.spin_result[reel] = self.reel_list[reel].reel_spin_result()
        return self.spin_result

    def check_wins(self, result):
        hits = {}
        horizontal = flip_horizontal(result)
        for row in horizontal:
            for sym in row:
                if row.count(sym) > 2:  # If the same symbol is seen more than twice
                    # Potential win
                    possible_win = [idx for idx, val in enumerate(row) if sym == val]

                    # Check possible_win for a subsequence longer than 2 and add to hits
                    if len(longest_seq(possible_win)) > 2:
                        hits[horizontal.index(row) + 1] = [sym, longest_seq(possible_win)]

        if hits:
            self.can_animate = True
            return hits

    def pay_player(self, win_data, curr_player):
        multiplier = 0
        spin_payout = 0
        players = []

        for v in win_data.values():  # Sets all the values for the data after a spin has been done
            multiplier += len(v[1])
        spin_payout = (multiplier * curr_player.bet_size)
        curr_player.balance += spin_payout
        self.machine_balance -= spin_payout
        curr_player.last_payout = spin_payout
        curr_player.total_won += spin_payout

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

        curr_player.balance = int(curr_player.balance)
        # print(self.balance)

        self.current_player_data[2] = str(curr_player.balance)  # Replace old balance with new
        if curr_player.balance < curr_player.balance:
            curr_player.bet_size = curr_player.balance

        f = open('User_Data.txt', 'w')
        players[key] = self.current_player_data
        for line in players:
            f.write(' '.join(line))
            f.write("\n")
        f.close()


    def play_win_sound(self, win_data):
        sum = 0
        for item in win_data.values():
            sum += len(item[1])
        # if sum == 3: self.win_three.play() # TODO Erase comments when done winning sounds
        # elif sum ==4: self.win_four.play()
        # elif sum > 4: self.win_five.play()

    def win_animation(self):
        # Checks to see if an animation should be played and if a win has actually occurred
        if self.win_animation_ongoing and self.win_data:
            for k, v in list(self.win_data.items()):
                if k == 1:  # Determines which row the win has occurred
                    animationRow = 3  # Flips index for simplicity
                elif k == 3:
                    animationRow = 1
                else:
                    animationRow = 2
                animationCols = v[1]  # v[1] is a list of indices where the icon has occurred
                for reel in self.reel_list:
                    if reel in animationCols and self.can_animate:
                        self.reel_list[reel].symbol_list.sprites()[animationRow].fade_in = True
                    for symbol in self.reel_list[reel].symbol_list:
                        if not symbol.fade_in:  # Plays fade out once win is gone
                            symbol.fade_out = True

    def update(self, delta_time):
        self.cooldowns()
        self.input()
        self.draw_reels(delta_time)
        for reel in self.reel_list:
            self.reel_list[reel].symbol_list.draw(self.display_surface)  # Draws the reels on the screen
            self.reel_list[reel].symbol_list.update()
        self.ui.update()
        self.win_animation()

    def load_user_data(self):  # Function that loads user_data and puts into a readable list for the code
        f = open('User_Data.txt', 'r')
        players = []

        Lines = f.readlines()

        # Strips the newline character
        for line in Lines:
            line = line.split()
            players.append(line)

        # print(players[1])
        # print(self.current_player_data)
        # Gets the user info by checking the first line to see which user is currently playing
        key = players[0]
        key = int(key[0])
        self.current_player_data = players[key]
        balance = float(self.current_player_data[2])

        return balance