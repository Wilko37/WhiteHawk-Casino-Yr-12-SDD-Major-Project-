# Display Settings
Default_Image_Size = (300, 300)
FPS = 120
start_x, start_y = 0, -300
x_offset, y_offset = 20, 0

# Define the dimensions of the screen
display_width = 1600
display_height = 1000

# Define the background colour using RGB color coding.
background_colour = (0, 0, 0)

# Define common colours
white = (255, 255, 255)
black = (0, 0, 0)
grey = (167, 169, 172)

red = (239, 67, 55)
green = (138, 186, 76)
orange = (255, 167, 135)
orange_2 = (255, 151, 113)
purple = (39, 35, 93)
pink = (255, 111, 145)
blue = (70, 137, 200)
backdrop_purple = (27, 20, 74)

bright_red = (255, 0, 0)
bright_green = (0, 255, 0)
bright_orange = (250, 178, 152)
bright_orange_2 = (255, 167, 135)
bright_purple = (52, 51, 117)
bright_pink = (255, 138, 165)
bright_blue = (110, 231, 255)

# General Image Paths
Grid_Image_Path = 'images/gridline.png'
Back_Button = 'images/back_button.png'
Back_Button_Bright = 'images/back_button_BRIGHT.png'
Help_Button = 'images/help_button.png'
Help_Button_Bright = 'images/help_button_BRIGHT.png'
Game_Indices = [1, 2, 3]  # 0 and 4 are outside of play area
sym_path = r'images/Slot_Symbols'
start_button = r'images/start_button.png'
start_button_bright = r'images/start_button_BRIGHT.png'
balance_bar = r'images/balance_bar.png'
wager_bar = r'images/wager_bar.png'

# Background Image Paths
Background_Image = r'images/start_image.png'
Start_Screen_Image = r"images/start_screen_background.png"
Profiles_Background_Image = r"images/profiles_background.png"
Username_Background_Image = r"images/username_background.png"
Initial_Password_Background_Image = r'images/initial_password_background.png'
Password_Background_Image = r"images/password_background.png"
Initial_Help_Background_Image = r'images/Initial_Help_Background.png'
Game_Selection_Background_Image = r"images/game_select_background.png"
Mines_Background_Image = r'images/Mines_Background.png'
Crash_Background_Image = r"images/crash_background.png"
Keno_Background_Image = r"images/keno_background.png"
Slots_Background_Image = r"images/slots_background.png"
Settings_Background_Image = r"images/settings_background.png"
Loading_Screen_Image = r"images/loading_screen.png"

# Help Screen Backgrounds
Keno_Help_Background = r'images/Keno_Help_Screen.png'
Slots_Help_Background = r'images/Slots_Help_Screen.png'
Crash_Help_Background = r'images/Crash_Help_Screen.png'
Mines_Help_Background = r'images/Mines_Help_Screen.png'

# Text
Text_Colour = 'White'
UI_Font = "images/font/good_times_font.otf"
UI_Font_Size = 30
Win_Font_Size = 60

Base_Font = "images/font/Inter-Bold.ttf"
Base_Font_Size = 32
Base_Font_Size_Small = 30

# 5 Symbols for Demo
symbols = {
    'diamond': f"{sym_path}/0_diamond.png",
    'floppy': f"{sym_path}/0_floppy.png",
    'hourglass': f"{sym_path}/0_hourglass.png",
    'seven': f"{sym_path}/0_seven.png",
    'telephone': f"{sym_path}/0_telephone.png"
}

# 4 Symbols for More wins
'''symbols = {
    'diamond': f"{sym_path}/0_diamond.png",
    'floppy': f"{sym_path}/0_floppy.png",
    'hourglass': f"{sym_path}/0_hourglass.png",
    'hourglass2': f"{sym_path}/0_hourglass.png",
    'telephone': f"{sym_path}/0_telephone.png"
}'''

# Frame for Rocket GIF
rocket_frames = [
    f"images/Rocket_GIF_Frames/frame_0_delay-0.04s.gif",
    f"images/Rocket_GIF_Frames/frame_2_delay-0.04s.gif",
    f"images/Rocket_GIF_Frames/frame_3_delay-0.04s.gif",
    f"images/Rocket_GIF_Frames/frame_4_delay-0.04s.gif",
    f"images/Rocket_GIF_Frames/frame_5_delay-0.04s.gif",
    f"images/Rocket_GIF_Frames/frame_6_delay-0.04s.gif",
    f"images/Rocket_GIF_Frames/frame_7_delay-0.04s.gif",
    f"images/Rocket_GIF_Frames/frame_8_delay-0.04s.gif",
    f"images/Rocket_GIF_Frames/frame_9_delay-0.04s.gif",
]


# Define the basic in-game text
def text_objects(text, font):
    textSurface = font.render(text, True, black)
    return textSurface, textSurface.get_rect()


def text_objects_white(text, font):
    textSurface = font.render(text, True, white)
    return textSurface, textSurface.get_rect()


def text_objects_grey(text, font):
    textSurface = font.render(text, True, grey)
    return textSurface, textSurface.get_rect()


def text_objects_green(text, font):
    textSurface = font.render(text, True, green)
    return textSurface, textSurface.get_rect()


def text_objects_red(text, font):
    textSurface = font.render(text, True, red)
    return textSurface, textSurface.get_rect()
