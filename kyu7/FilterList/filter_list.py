"""
    We have needed to create a function that 
    filter a list of integers from any type
    and keeps the integers !

    """
def filter_list(l: list):

    filtered_list:list[int, str] = []
    for item in l:
        if isinstance(item, int):
            filtered_list.append(item)

    return filtered_list

print(filter_list([1,2,3,4,'hello']))
