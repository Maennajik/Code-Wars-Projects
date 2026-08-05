def count_positives_sum_negatives(arr) -> list[int]:

    if not arr:
        return []

    pos_count = 0
    temp = 0

    for item in arr:
        if item < 0:
            temp += item
        elif item > 0:
            pos_count += 1

    return [pos_count, temp]

# print(count_positives_sum_negatives([0, 2, 3, 0, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14]),[8,-50])
# print(count_positives_sum_negatives([0,0,0,0,0,0,0,0,0]),[0,0])
