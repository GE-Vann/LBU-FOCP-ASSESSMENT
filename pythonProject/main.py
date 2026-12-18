import random

print("---GEV Hangman 1.18---")


command = "none"
twoDArray = []

def updateTwoDArray():
    csv = open("CSV", "r")
    for line in csv:
        newLine = (line.strip("\n")).split(",")
        twoDArray.append(newLine)
    csv.close()

def saveTwoDArray():
    toWrite = ""
    csv = open("CSV", "w")

    for row in twoDArray:
        toWrite = ",".join(row)
        toWrite += "\n"
        csv.write(toWrite)
    csv.close()


def writeTwoDArray(item,difficulty):


    if testDifficulty(difficulty) != -1:
        twoDArray[testDifficulty(difficulty)].append(item)
        saveTwoDArray()



    else:
        twoDArray.append([difficulty])
        twoDArray[testDifficulty(difficulty)].append(item)
        saveTwoDArray()

    saveTwoDArray()

def testDifficulty(difficulty):
    try:
        i=0


        for item in twoDArray:

            if difficulty.upper() == item[0].upper():
                return i
            i += 1

        return -1
    except:
        return -1


def removeTwoDArray(word,difficulty):
    test = testDifficulty(difficulty)
    if test != -1:
        if word != difficulty:
            if word in twoDArray[test]:
                twoDArray[test].remove(word)

                if len(twoDArray[test]) <= 1:
                    twoDArray.remove(twoDArray[test])
                saveTwoDArray()
            else:
                print("Word not in difficulty selected")

        else:
            print("Word cannot be same as difficulty")
    else:
        print("Difficulty not found")





updateTwoDArray()





while command != "EXIT":
    command = (input("Enter command: ")).upper()
    if command == "EXIT":
        print("Saving and exiting...")
        saveTwoDArray()
        print("Saved")


    elif command == "UPDATE":
        print("Updating word list...")
        updateTwoDArray()
        print("Updated")


    elif command == "START":
        difficulty = input("Please choose a difficulty: ").upper()
        test = testDifficulty(difficulty)

        if test != -1:
            pass
            wordList = twoDArray[test]
            randomWordIndex = random.randint(1, len(wordList)-1)
            randomWord = wordList[randomWordIndex].upper()
            lives = 6

            solved = False
            failed = False

            guessedLetters = []
            hiddenWord = ["_"]*len(randomWord)



            while solved == False and failed == False:
                print("".join(hiddenWord))
                print(lives, "lives remaining")
                guessedLetter = input("Guess a letter: ").upper()

                if guessedLetter in guessedLetters:
                    print("You already guessed this letter")

                else:
                    if len(guessedLetter) == 1:
                        guessedLetters.append(guessedLetter)
                        if guessedLetter in randomWord:
                            print("You guessed correctly")
                            i = 0
                            for letter in randomWord:
                                if letter == guessedLetter:
                                    hiddenWord[i] = letter
                                i += 1

                        else:
                            print("You guessed incorrectly")
                            lives -= 1
                    else:
                        if randomWord == guessedLetter:
                            print("You guessed correctly")
                            solved = True
                        else:
                            print("You guessed the word wrong")
                            lives -= 1

                    if "_" not in hiddenWord:
                        print("You guessed the word")
                        solved = True

                    if lives == 0:
                        print("You ran out of lives, the word was", randomWord)
                        failed = True

        else:
            print("Difficulty does not exist")

    elif command == "SAVE":
        print("Saving word list...")
        saveTwoDArray()
        print("Saved")

    elif command == "ADD":
        difficulty = input("Please choose a difficulty to add to: ").lower()
        word = input("Please choose a word to add: ").lower()
        writeTwoDArray(word, difficulty)

    elif command == "REMOVE":
        difficulty = input("Please choose a difficulty to remove from: ").lower()
        word = input("Please choose a word to remove: ").lower()
        removeTwoDArray(word, difficulty)




    elif command == "LIST":
        index = 0
        for i in twoDArray:
            print(str(i[0])+": ",end="")
            for j in range (1, len(twoDArray[index])):
                print(i[j] ,end="")
                if j != len(twoDArray[index])-1:
                    print(", ",end="")

            index += 1

            print("")

    elif command == "CMDS" or command == "?":

        print("Available commands:")

        print("START: begins the game")
        print("UPDATE: updates the word list to include manual changes to the CSV")
        print("SAVE: saves the word list to CSV")
        print("ADD: adds a word/difficulty to the word list")
        print("REMOVE: removes a word/difficulty from the word list")
        print("LIST: lists all difficulties and words")
        print("EXIT: saves and exits the program")


    else:
        print("unrecognized command, type \"CMDS\" or \"?\" to see full list of commands")










