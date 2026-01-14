def sort_dictionaryni (d):
    return sorted(d, key=d.get)


my_dict = {
    "t": 3,
    "p": 1,
    "y": 2,
    "o": 5,
    "h": 4,
    "n": 6,
}

for i in sort_dictionaryni(my_dict):
    print(i)
