from SlotsGame.player import Player
from Settings import *
import pygame
import random


class UI:
    def __init__(self, player):
        self.player = player
        self.display_surface = pygame.display.get_surface()
        self.font, self.bet_font = pygame.font.Font(UI_Font, UI_Font_Size), pygame.font.Font(UI_Font, UI_Font_Size)
        self.win_font = pygame.font.Font(UI_Font, Win_Font_Size)  # Same font but bigger text
        self.win_text_angle = random.randint(-4, 4)
        self.balance_bar = pygame.image.load(balance_bar)
        self.wager_bar = pygame.image.load(wager_bar)

    def display_info(self):
        player_data = self.player.get_data()

        self.display_surface.blit(self.balance_bar, (636, 37))
        self.display_surface.blit(self.wager_bar, (30, 915))

        largeText = pygame.font.Font(Base_Font, 50)
        TextSurf, TextRect = text_objects_white(f"${player_data['balance']}", largeText)
        TextRect.center = (800, 77)
        self.display_surface.blit(TextSurf, TextRect)

        # Print last win if applicable
        if self.player.last_payout:  # Checks and sees if there was a last win
            last_payout = player_data['last_payout']
            win_surf = self.win_font.render("WIN! $" + last_payout, True, Text_Colour, None)
            x1 = 800  # (Midpoint)
            y1 = self.display_surface.get_size()[1] - 60
            win_surf = pygame.transform.rotate(win_surf, self.win_text_angle)
            win_rect = win_surf.get_rect(center=(x1, y1))
            self.display_surface.blit(win_surf, win_rect)

    def update(self):
        # Makes a black rectangle at the bottom of the screen to stop symbols from appearing there
        pygame.draw.rect(self.display_surface, backdrop_purple, pygame.Rect(0, 900, 1600, 100))
        self.display_info()
