def makePredatorsFromMatrixWhoEatWhoAndAnimalNames(matrixWhoEatWho: list[list],
                                                   animalNames: dict) -> dict:
    predators = {}
    for predator in animalNames.items():  # predator = (key, value)
        predators[predator[1]] = []
        for i in range(len(matrixWhoEatWho)):
            if matrixWhoEatWho[predator[0]][i] == 1:
                predators[predator[1]].append(animalNames[i])
    return predators
