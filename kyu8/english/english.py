def find_sequence(sequence: str) -> bool:
    word = "english"
    sequence = sequence.lower()

    return word in sequence

# best practice bellow :
def sp_eng(sentence):
    return 'english' in sentence.lower()

# print(find_sequence('asd;fasdenglish1231'))
