"""
    what we have? 
        string of numbers "1 2 3 4 5" sperated by spaces
    can int(work with that) no,
    instead: 
    1: we need to get red of the 'spaces'
    how to do so ?
    using split, and key= for mini functions
        basically split get me the numbers sperated
    after we get them sperated
    we have to find the max integer value of a list of strings !!!
    that's why we do max(..., key=int)
    then the subject want as to return the string number
    >
        So we created two variables min and max
        and assigned a numbers for them

    """

def high_and_low(numbers: str) -> str:

    if not numbers:
        return ""

    non_space_numbers: list[int] = numbers.split()
    max_val = max(non_space_numbers, key=int)
    min_val = min(non_space_numbers, key=int)
    numbers = max_val + ' ' + min_val
    return numbers


print(high_and_low('1 9 3 4 -5'))

