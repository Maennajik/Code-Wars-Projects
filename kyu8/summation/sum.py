def summation(num: int) -> int:

    temp: int = 0
    while (num > 0):
        temp += num
        num -= 1

    return temp
