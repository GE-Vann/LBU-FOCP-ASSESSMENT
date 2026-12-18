from logging import warn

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
        print(row)
        csv.write(toWrite)
    csv.close()


def writeTwoDArray(item,difficulty):
    print(testDifficulty(difficulty))

    if testDifficulty(difficulty) != -1:
        twoDArray[testDifficulty(difficulty)].append(item)
        saveTwoDArray()

        print(difficulty)

    else:
        twoDArray.append([difficulty])
        twoDArray[testDifficulty(difficulty)].append(item)
        saveTwoDArray()

        print()

def testDifficulty(difficulty):
    try:
        i=0
        print(twoDArray)
        print(difficulty)
        for item in twoDArray:

            if difficulty.upper == item[0].upper:
                return i
            i += 1

        return -1
    except:
        return -1




updateTwoDArray()
saveTwoDArray()
writeTwoDArray("hope","hard")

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
        difficulty = input("Please choose a difficulty").upper()
        test = testDifficulty(difficulty)

        if test != -1:
            pass
            print(test)
        else:
            print("invalid difficulty")
            print(test)

    elif command == "SAVE":
        print("Saving word list...")
        saveTwoDArray()
        print("Saved")

updateTwoDArray()
print(twoDArray)
saveTwoDArray()

writeTwoDArray("hope","hard")














