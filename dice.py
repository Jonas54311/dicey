from random import randint
spela = True
while spela == True:
    spelare1_score = 0
    spelare2_score = 0
    print("tärningsspel")
    spelare1 = input("spelare 1 namn: ")
    spelare2 = input("spelare 2 namn: ")
    gamemode = input("best av eller försten till? ")
    if gamemode == "best av":
        rundor = int(input("hur många rundor? "))
        for i in range(rundor):
            spelare1_slag = randint(1, 6)
            spelare2_slag = randint(1, 6)
            print(f"{spelare1} fick {spelare1_slag}")
            print(f"{spelare2} fick {spelare2_slag}")
            if spelare1_slag > spelare2_slag:
                print(f"{spelare1} fick poäng")
                spelare1_score += 1
            elif spelare2_slag > spelare1_slag:
                print(f"{spelare2} fick poäng")
                spelare2_score += 1
            else:
                print("ingen fick poäng")
            print("current score:")
            print(f"{spelare1}:{spelare1_score}, {spelare2}:{spelare2_score}")
            input("press enter to continue")
    else:
        rundor = int(input("försten till vad? "))
        while spelare1_score < rundor and spelare2_score < rundor:
            print("grferergegr4e3gwerg3rggrrwrerf4r43434f4")
            spelare1_slag = randint(1, 6)
            spelare2_slag = randint(1, 6)
            print(f"{spelare1} fick {spelare1_slag}")
            print(f"{spelare2} fick {spelare2_slag}")
            if spelare1_slag > spelare2_slag:
                print(f"{spelare1} fick poäng")
                spelare1_score += 1
            elif spelare2_slag > spelare1_slag:
                print(f"{spelare2} fick poäng")
                spelare2_score += 1
            else:
                print("ingen fick poäng")
            print("current score:")
            print(f"{spelare1}:{spelare1_score}, {spelare2}:{spelare2_score}")
            input("press enter to continue")
    print("final score:")
    print(f"{spelare1}: {spelare1_score}, {spelare2}: {spelare2_score}")
    if spelare1_score == spelare2_score:
        print("det blev oavgjort")
    elif spelare1_score > spelare2_score:
        print(f"{spelare1} vann")
    else:
        print(f"{spelare2} vann")
    igen = input("vill du spela igen?(y/n) ")
    if igen == "n":
        spela = False