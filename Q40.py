games = ["GTA V", "Minecraft", "Valorant"]
prices = [4500, 2500, 0]

for i in range(len(games)):
    print(games[i], "-", prices[i])

    if prices[i] == 0:
        print("Free Game")