def makeFoodChainFromMatrixWhoEatWhoAndAnimalNames(matrixWhoEatWho: list[list],
                                                   animalNames: dict,
                                                   preyOrPredator: bool) -> dict:
    predators = {}
    valueToTest = -1
    if preyOrPredator:
        valueToTest = 1
    for predator in animalNames.items():  # predator = (key, value)
        predators[predator[1]] = []
        for i in range(len(matrixWhoEatWho)):
            if matrixWhoEatWho[predator[0]][i] == valueToTest:
                predators[predator[1]].append(animalNames[i])
    return predators


def makePredatorsFromMatrixWhoEatWhoAndAnimalNames(matrixWhoEatWho: list[list],
                                                   animalNames: dict, ) -> dict:
    return makeFoodChainFromMatrixWhoEatWhoAndAnimalNames(matrixWhoEatWho, animalNames, True)


def makePreysFromMatrixWhoEatWhoAndAnimalNames(matrixWhoEatWho: list[list],
                                               animalNames: dict) -> dict:
    return makeFoodChainFromMatrixWhoEatWhoAndAnimalNames(matrixWhoEatWho, animalNames, False)
