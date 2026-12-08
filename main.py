from foodChain import *
from manageFile import getAnimalsDictionariesFromFile, fillListFromFileContent

if __name__ == '__main__':
    animalsIndex, indexAnimals = getAnimalsDictionariesFromFile('chaine.txt')
    matrixWhoEatWho = []
    fillListFromFileContent("chaine.txt", matrixWhoEatWho)
    a = makePredatorsFromMatrixWhoEatWhoAndAnimalNames(matrixWhoEatWho, indexAnimals)
    print(a)
    b = makePreysFromMatrixWhoEatWhoAndAnimalNames(matrixWhoEatWho, indexAnimals)
    print(b)
