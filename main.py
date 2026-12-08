from manageFile import getAnimalsDictionariesFromFile, fillListFromFileContent

if __name__ == '__main__':
    a, b = getAnimalsDictionariesFromFile('chaine.txt')
    print(a)
    print(b)
    matrixWhoEatWho = []
    fillListFromFileContent("chaine.txt", matrixWhoEatWho)
    print(matrixWhoEatWho)
