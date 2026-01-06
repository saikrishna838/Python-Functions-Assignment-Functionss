def count_of_lowercase_and_uppercase_letters(arg_1):
    count1 = 0
    count2 = 0
    for char in arg_1:
        if char.isupper():
            count1 = count1 + 1
    print(count1)
    for char in arg_1:
        if char.islower():
            count2 = count2 + 1
    print(count2)
    return arg_1



word = input()
result = count_of_lowercase_and_uppercase_letters(arg_1 = word)

