''' Tic Tac Toe Game

theBoard = {
    '7': ' ', '8': ' ', '9': ' ',
    '4': ' ', '5': ' ', '6': ' ',
    '1': ' ', '2': ' ', '3': ' '
}

board_keys = list(theBoard.keys())

def printBoard(board):
    print(board['7'] + '|' + board['8'] + '|' + board['9'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['1'] + '|' + board['2'] + '|' + board['3'])

def game():
    turn = 'X'
    count = 0

    for i in range(9):
        printBoard(theBoard)
        print("It's your turn, " + turn + ". Move to which place?")
        move = input()

        if move not in theBoard:
            print("Invalid move. Try again.")
            continue

        if theBoard[move] == ' ':
            theBoard[move] = turn
            count += 1
        else:
            print("That place is already filled.\nMove to which place?")
            continue

        # Check for win after 5 moves
        if count >= 5:
            # All possible win combinations
            if ((theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ') or
                (theBoard['4'] == theBoard['5'] == theBoard['6'] != ' ') or
                (theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ') or
                (theBoard['7'] == theBoard['4'] == theBoard['1'] != ' ') or
                (theBoard['8'] == theBoard['5'] == theBoard['2'] != ' ') or
                (theBoard['9'] == theBoard['6'] == theBoard['3'] != ' ') or
                (theBoard['7'] == theBoard['5'] == theBoard['3'] != ' ') or
                (theBoard['1'] == theBoard['5'] == theBoard['9'] != ' ')):
                printBoard(theBoard)
                print("\nGame Over.\n")
                print("**** " + turn + " won! ****")
                return

        # If all places filled and no win → draw
        if count == 9:
            printBoard(theBoard)
            print("\nGame Over.\n")
            print("It's a Draw!")
            return

        # Switch turn
        turn = 'O' if turn == 'X' else 'X'

    # Restart
    restart = input("Do you want to play again? (y/n): ")
    if restart.lower() == 'y':
        for key in board_keys:
            theBoard[key] = ' '
        game()


if __name__ == "__main__":
    game()'''

#Guess the number game

import random
import time

number = random.randint(1,100)

def intro():
    print("May I ask you for your name?")

the function
    global name
    name = input()
    print(name + ", we are going to play a game. I am thinking of a number between 1 and 100")
    if(number%2==0):
        x='even'
    else:
        x='odd'

    print("\nThis is an {} number".format(x))
    time.sleep(.5)
    print("Go ahead.Guess")

def pick():
    guessesTaken = 0

while guessesTaken < 6:
    time.sleep(.25)
    enter=input("Guess:")

    try:
        guess = int(enter)
        if guess<=100 and guess>1:
            guessesTaken=guessesTaken+1
            if guessesTaken<6:
                print("The guess of the number that you have entered is too low")
                if guess>number
                print("The guess of the number that you have entered is too high")
                if guess != number:
                    time.sleep(.5)
                    print("Try again")
                    if guess == number:
                        break
                    if guess>100 or guess<1:
                        print("Silly Goose. That number is not in the range")
                        time.sleep(.25)
                        print("Please enter a number between 1 and 100")
                        except:
                            print("I do not think that "+enter+"is a number. Sorry")
                            if guess == number:
                                guessesTaken = str(guessesTaken)
                                print('Good job,{}! You guessed my number in {} guesses!'.format(name,guessesTaken))
                                if guess != number:
                                    print('Nope. The number I was thinking of was' +str(number))
                                    playagain = "yes"
                                    while olayagain == "yes" or playagain == "y" or playagain == "Yes":
                                        intro()
                                        pick()
                                        print("Do you want to play again ?")
                                        playagain = input()