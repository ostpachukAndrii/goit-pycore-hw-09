def find_min_coins(amount):
    # Доступні номінали монет
    coins = [50, 25, 10, 5, 2, 1]

    # dp[i] - мінімальна кількість монет для суми i
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    # parent[i] - яку монету використали для отримання суми i
    parent = [-1] * (amount + 1)

    # Заповнюємо таблицю dp
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                parent[i] = coin

    if dp[amount] == float("inf"):
        return {}

    # Відновлюємо результат
    result = {}
    current = amount
    while current > 0:
        coin = parent[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result


print(find_min_coins(113))  # {1: 1, 2: 1, 10: 1, 50: 2}
print(find_min_coins(87))  # {2: 1, 10: 1, 25: 1, 50: 1}
print(find_min_coins(99))  # {2: 2, 10: 2, 25: 1, 50: 1}
