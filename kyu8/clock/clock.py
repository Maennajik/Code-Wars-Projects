def past(h: int, m: int, s: int):

    res: int = 0

    if (0 <= h <= 23 and 0 <= m <= 59 and 0 <= s <= 59):
                res = (h * 60 * 60) + (m * 60) + s

    return res * 1000

# print(past(0, 1, 1))
