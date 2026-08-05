def litres(time: float) -> int:
    liters_per_hour = 0.5
    return round(time // (1 / liters_per_hour))

# print(litres(123))
