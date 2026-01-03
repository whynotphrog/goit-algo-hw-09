import time

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount):
    result = {}
    for coin in COINS:
        count = amount // coin
        if count > 0:
            result[coin] = count
            amount -= coin * count
    return result


def find_min_coins(amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    prev = [0] * (amount + 1)

    for coin in COINS:
        for i in range(coin, amount + 1):
            if dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev[i] = coin

    result = {}
    while amount > 0:
        coin = prev[amount]
        result[coin] = result.get(coin, 0) + 1
        amount -= coin

    return result


if __name__ == "__main__":
    amount = 113

    start = time.time()
    greedy_result = find_coins_greedy(amount)
    greedy_time = time.time() - start

    start = time.time()
    dp_result = find_min_coins(amount)
    dp_time = time.time() - start

    print("Greedy:", greedy_result, f"Time: {greedy_time:.6f}")
    print("Dynamic:", dp_result, f"Time: {dp_time:.6f}")