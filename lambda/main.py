from strategies import strategies, min_strategy, max_strategy

# Дані
data = [10, 20, 30, 40, 50]

# Вивід результатів всіх стратегій
print("Дані:", data)
for name, func in strategies.items():
    print(f"{name}: {func(data)}")

# Мінімальна та максимальна стратегія
print("Стратегія з мінімальним результатом:", min_strategy(strategies, data))
print("Стратегія з максимальним результатом:", max_strategy(strategies, data))
