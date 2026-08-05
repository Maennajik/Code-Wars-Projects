def remove(s: str) -> str:
    if not s:
        return ''
    if s[-1] == "!":
        return s[:-1]
    else:
        return s

# another way , pythonic : hint : user removesuffix()

# print(remove('Hi!'))
# print(remove('Hi!!!'))
# print(remove('!Hi'))
# print(remove('!Hi!'))
# print(remove('Hi! Hi!'))
# print(remove('Hi'))
