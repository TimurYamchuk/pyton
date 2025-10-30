import statistics

# Наші дані
data = [10, 20, 30, 40, 50]

# Стратегії обчислення середнього
strategies = {
    "arithmetic": lambda x: sum(x)/len(x),                     # звичайне середнє арифметичне
    "geometric": lambda x: statistics.geometric_mean(x),      # геометричне середнє
    "harmonic": lambda x: statistics.harmonic_mean(x),        # гармонійне середнє
    "median": lambda x: statistics.median(x)                  # медіана
}

def min_strategy(strategies, data):
    """Повертає назву стратегії з мінімальним результатом"""
    return min(strategies, key=lambda name: strategies[name](data))

def max_strategy(strategies, data):
    """Повертає назву стратегії з максимальним результатом"""
    return max(strategies, key=lambda name: strategies[name](data))
