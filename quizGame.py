# I am gonna welcome the player to the game
print('Welcome to the Quiz Game')

# I am gonna ask the player if they want to play my game.
playing = input('Would like to play the game? (yes or no) ')

if playing.lower() != 'yes':
    quit()
else:
    print("Great! Let's play")

# Scores
name = input('Name: ')
points = 0
# i am going to type in my questions.

answer = input('Which planet is known as the “Red Planet”? ')
if answer.lower() == 'mars':
    points = points + 1
    print('Well Done')
else:
    print("Incorrect")

answer = input('What is the currency of Japan?')
if answer.lower() == 'japanese yen':
    points = points + 1
    print('Well Done')
else:
    print("Incorrect")

answer = input('What is the most widely spoken language in the world?')
if answer.lower() == 'mandarin chinese':
    points = points + 1
    print('Well Done')
else:
    print("Incorrect")

answer = input('What comes once in a minute, twice in a moment, but never in a thousand years?')
if answer.lower() == 'm':
    points = points + 1
    print('Well Done')
else:
    print("Incorrect")

answer = input('What is the tallest land animal in the world?')
if answer.lower() == 'giraffe':
    points = points + 1
    print('Well Done')
else:
    print("Incorrect")

if points < 3:
    print(f'{name}, you had {points}, better lucky next time')
elif points > 3:
    print(f"{name}, you had {points}, you did well")
else:
    print(f'{name}, you had {points}, Good!')