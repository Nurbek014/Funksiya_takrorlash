def stydent_balli(students):
    student = {}
    for name, sub in students.items():
        student[name] = sum(sub.values()) / len(sub)
    return student


students = {
    "Ali": {"math": 90, "en": 80},
    "Vali": {"math": 70, "en": 85}
}

ortacha  = stydent_balli(students)
print(f"Natija: Ali: {ortacha['Ali']}, Vali: {ortacha['Vali']}")
