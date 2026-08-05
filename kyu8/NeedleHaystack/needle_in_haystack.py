def find_needle(haystack: list[str]):

    target_string = 'needle'

    for i in range(len(haystack)):
        if haystack[i] == target_string:
            return f"found the needle at position {i}"

# Best practice bellow :
#
# def find_needle(haystack):
#     return f'found the needle at position {haystack.index("needle")}'

# print(find_needle(["hay", "junk", "hay", "hay", "moreJunk", "needle", "randomJunk"]))
