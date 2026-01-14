def ombor_info(ombor):
    count = 0
    for maxsulott in ombor:
        count += maxsulott["miqdor"]

    sorted_items = sorted(ombor, key=lambda x: x["miqdor"])
    least_3 = [maxsulott["mahsulot"] for maxsulott in sorted_items[:3]]

    return count, least_3


ombor = [
    {"mahsulot": "olma", "miqdor": 5},
    {"mahsulot": "nok", "miqdor": 9},
    {"mahsulot": "shaftoli", "miqdor": 7},
    {"mahsulot": "anor", "miqdor": 4},
    {"mahsulot": "banan", "miqdor": 6},
    {"mahsulot": "uzum", "miqdor": 8},
    {"mahsulot": "gilos", "miqdor": 2},
    {"mahsulot": "tarvuz", "miqdor": 1},
    {"mahsulot": "qovun", "miqdor": 3},
    {"mahsulot": "limon", "miqdor": 5}
]

count, least = ombor_info(ombor)
print(f"Umumiy mahsulotlar miqdori: {count}")
print(f"Eng kam qolgan 3 ta mahsulot: {', '.join(least)}")
