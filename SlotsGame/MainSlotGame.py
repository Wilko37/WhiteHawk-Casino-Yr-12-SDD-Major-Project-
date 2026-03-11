# Import necessary packages

import pygame
import sys
import pygame_textinput

# Import necessary functions from other files

from SlotsGame.machine import Machine
from Settings import *
from commonCode import CommonCode


class SlotsGame:
    def __init__(self, gameDip):

        self.running = True
        self.gameDisplay = gameDip
        self.CC = CommonCode(self.gameDisplay)  # Get methods from CommonCode class

        self.machine = Machine()  # Get methods from Machine class
        self.delta_time = 0
        self.start_time = 0

        # Load images
        self.Back_Button_Image = pygame.image.load(Back_Button)
        self.Back_Button_Image_Bright = pygame.image.load(Back_Button_Bright)
        self.Help_Button_Image = pygame.image.load(Help_Button)
        self.Help_Button_Image_Bright = pygame.image.load(Help_Button_Bright)
        self.gb_image = pygame.image.load(Slots_Background_Image).convert_alpha()
        self.grid_image = pygame.image.load(Grid_Image_Path).convert_alpha()

    def exitGame(self):
        self.running = False

    def help_screen(self):  # This is here because of how pygame buttons work
        self.CC.help_screen(Slots_Help_Background)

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
                            self.machine.currPlayer.bet_size = int(textinput.value)
                        else:
                            self.machine.currPlayer.bet_size = 0

            # Time Variables
            self.delta_time = (pygame.time.get_ticks() - self.start_time) / 1000

            self.gameDisplay.fill(background_colour)
            self.gameDisplay.blit(self.gb_image, (0, 0))  # First Draw Background
            self.machine.update(self.delta_time)  # Then Draw all animations
            self.gameDisplay.blit(self.grid_image, (0, 0))  # Then draw grid (so icons go under gridline)

            # Blit the buttons and background
            self.CC.image_button(self.Back_Button_Image, self.Back_Button_Image_Bright, 1449, 31,
                                 self.Back_Button_Image.get_width(),
                                 self.Back_Button_Image.get_height(), self.exitGame)
            self.gameDisplay.blit(textinput.surface, (93, 924))
            self.CC.image_button(self.Help_Button_Image, self.Help_Button_Image_Bright, 34, 21,
                                 self.Help_Button_Image.get_width(),
                                 self.Help_Button_Image.get_height(), self.help_screen)
            pygame.display.update()
            pygame.time.Clock().tick(FPS)


if __name__ == "__MainSlotGame__":
    game = Game()
    game.run()
