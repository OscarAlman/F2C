starting_countdown = int(input('tell me what number to start the countdown at '))

for x in range(starting_countdown,0,-1):    
    print(x)
    starting_countdown = starting_countdown - 1
    if starting_countdown == 0:
        print('we are goinggggggggggggggggggggggggg!')