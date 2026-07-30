games = ["GTA V", "Minecraft", "FIFA"]
prices = [4500, 3000, 6000]

for i in range(len(games)):
    if prices[i] >= 5000:
        sale = prices[i] * 0.20
    else:
        sale = prices[i] * 0.10

    print(games[i], prices[i] - sale)