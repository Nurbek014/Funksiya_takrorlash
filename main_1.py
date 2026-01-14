def words(matn):
    suz = matn.split()
    bormi = {}
    for w in suz:
        bormi[w] = bormi.get(w, 0) + 1
    sorted_words = sorted(bormi, key=bormi.get, reverse=True)
    return sorted_words[:3]


matn = "olma nok olma gilos olma nok shaftoli"
print(words(matn))
