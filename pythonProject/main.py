import random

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
                            print("You guessed the word")
                            solved = True
                        else:
                            print("You guessed the word wrong, the word was", randomWord)
                            lives -= 1

                    if "_" not in hiddenWord:
                        print("You guessed the word")
                        solved = True

                    if lives == 0:
                        print("You ran out of lives, the word was", randomWord)
                        failed = True

        else:
            print("invalid difficulty")
            print(test)

    elif command == "SAVE":
        print("Saving word list...")
        saveTwoDArray()
        print("Saved")

    elif command == "ADD":
        difficulty = input("Please choose a difficulty to add to: ").lower()
        word = input("Please choose a word to add: ").lower()
        writeTwoDArray(word, difficulty)


















