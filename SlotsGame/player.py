from Settings import *


class Player:
    def __init__(self):
        self.current_player_data = []
        self.balance = self.load_user_data()  # IMPORTANT TO CHANGE WHEN YOU HAVE MADE UNIVERSAL WALLET
        self.bet_size = 10.00
        self.last_payout = 0.00
        self.total_won = 0.00
        self.total_wager = 0.00

    def get_data(self):
        player_data = {}
        player_data['balance'] = "{:.2f}".format(self.balance)
        player_data['bet_size'] = "{:.2f}".format(self.bet_size)
        player_data['last_payout'] = "{:.2f}".format(self.last_payout) if self.last_payout else "N/A"
        player_data['total_won'] = "{:.2f}".format(self.total_won)
        player_data['total_wager'] = "{:.2f}".format(self.total_wager)
        return player_data

    def place_bet(self):
        bet = self.bet_size
        self.balance -= bet
        self.total_wager += bet
        players = []

        f = open('User_Data.txt', 'r')

        Lines = f.readlines()

        # Strips the newline character
        for line in Lines:
            line = line.split()
            players.append(line)

        f.close()

        self.balance = int(self.balance)
        # print(self.balance)

        key = players[0]
        key = int(key[0])
        self.current_player_data = players[key]

        self.current_player_data[2] = str(self.balance)  # Replace old balance with new
        if self.balance < self.bet_size:
            self.bet_size = self.balance

        players[key] = self.current_player_data
        f = open('User_Data.txt', 'w')
        for line in players:
            f.write(' '.join(line))
            f.write("\n")
        f.close()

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