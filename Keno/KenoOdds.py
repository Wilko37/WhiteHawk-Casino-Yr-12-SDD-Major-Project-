# This file determines the odds for each win in Keno
# The number on each dictionary specifics the odds for that amount of numbers picked
# (e.g. odds_2 is used for when the user selects just 2 numbers)
# The key specifies the number of matched numbers between user selected and computer generated lists
# The value specifics the payout ($) for betting $1

odds_1 = {
    1: 2
}

odds_2 = {
    2: 10
}

odds_3 = {
    3: 25,
    2: 2,
}

odds_4 = {
    4: 50,
    3: 5,
    2: 1
}

odds_5 = {
    5: 500,
    4: 15,
    3: 2
}

odds_6 = {
    6: 1500,
    5: 50,
    4: 5,
    3: 1
}

odds_7 = {
    7: 5000,
    6: 150,
    5: 15,
    4: 2,
    3: 1
}

odds_8 = {
    8: 15000,
    7: 400,
    6: 50,
    5: 10,
    4: 2
}

odds_9 = {
    9: 25000,
    8: 2500,
    7: 200,
    6: 25,
    5: 4,
    4: 1
}

odds_10 = {
    10: 200000,
    9: 10000,
    8: 500,
    7: 50,
    6: 10,
    5: 3
}