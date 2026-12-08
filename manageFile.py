def getAnimalsDictionariesFromFile(fileName: str) -> tuple[dict, dict]:
    animalsIndex = {}
    indexAnimals = {}
    animalsCount = 0
    animalsNames = []

    with open("./ressources/" + fileName, "r") as file:
        animalsCount = int(file.readline().replace('\n', ''))
        animalsNames = file.readline().replace('\n', '').split(" ")
        file.close()

    if len(animalsNames) == animalsCount:
        for i in range(animalsCount):
            animalsIndex[animalsNames[i]] = i
            indexAnimals[i] = animalsNames[i]

    return animalsIndex, indexAnimals


def fillListFromFileContent(fileName: str, matrix: list) -> None:
    with open("./ressources/" + fileName, "r") as file:
        animalsCount = int(file.readline().replace('\n', ''))
        file.readline()
        for i in range(animalsCount):
            whoEatWho = file.readline().replace('\n', '').split(' ')
            matrix.append([])
            for j in range(len(whoEatWho)):
                matrix[i].append(int(whoEatWho[j]))
        file.close()
