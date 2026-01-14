def removi_list(lst):
    suz = []
    for i in lst:
        if i != "" and i not in suz:
            suz.append(i)
    return suz


mylist = ["olma", "", "olma", "gilos", ""]
mylist = removi_list(mylist)
print(mylist)
