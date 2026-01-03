def find_coins_greedy(amount):
    # Доступні номінали монет у порядку спадання
    coins = [50, 25, 10, 5, 2, 1]
    result = {}

    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count

    return result


# Приклади використання
print(find_coins_greedy(113))  # {50: 2, 10: 1, 2: 1, 1: 1}
print(find_coins_greedy(87))  # {50: 1, 25: 1, 10: 1, 2: 1}
print(find_coins_greedy(99))  # {50: 1, 25: 1, 10: 2, 2: 2}
