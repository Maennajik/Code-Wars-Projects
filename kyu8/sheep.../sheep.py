def count_sheeps(sheep: list[bool]) -> int:
    if not sheep:
        return 0

    count: int = 0
    for bol in sheep:
        if bol is True:
            count += 1
    return count

# print(count_sheeps([True, False, True]))
