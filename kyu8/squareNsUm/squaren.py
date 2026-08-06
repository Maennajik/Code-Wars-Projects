def square_sum(numbers: int) -> int:

    lst: list[int] = []
    for number in numbers:
        lst.append(number ** 2)

    return sum(lst)


# print(square_sum([1,2,2]))
