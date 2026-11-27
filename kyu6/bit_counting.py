# this is one of the moset exciting problems I've ever solved

def find_largest_cmp(number: int) -> int:
    """
        this function is used to get the first largest number than the target
    """
        # for example :
        # what's the first number bigger number than 5 ?
        #   [8,4,2,1]

    n = 0 # starting point
    while (number >= 2**n): # is the number bigger than it's corresponding ?
        n += 1 # yes ? add 1
    return 2**n # return the 2 to the power of that index of the number

def bit_converter(number) -> list[int] | None:

    lst: list[int] = []
    target = find_largest_cmp(number)
    if number < 0:
        return None

    while target > 1:
        target //= 2
        if target <= number:
            lst.append(1)
            number -= target
        else:
            lst.append(0)
    return lst

def count_bits(n):
    sum = 0
    bits = bit_converter(n)
    if bits is None:
        return None
    for bit in bits:
        if bit == 1:
            sum += 1
    return sum

# all that can be solved in bin(n).count('1') LOL
