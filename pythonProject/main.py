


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
        for item in twoDArray:

            if difficulty == item[0]:

                return i
            i += 1

        return -1
    except:
        return -1







updateTwoDArray()
print(twoDArray)
saveTwoDArray()

writeTwoDArray("hope","hard")














