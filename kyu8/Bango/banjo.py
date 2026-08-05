def are_you_playing_banjo(name) -> str:
    if not name:
        return ''

    if (name[0] == 'r' or name[0] == 'R'):
        return f"{name} plays banjo"
    else:
        return f"{name} does not play banjo"

# print(are_you_playing_banjo('maen'))
