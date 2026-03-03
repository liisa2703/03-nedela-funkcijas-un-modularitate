# data_collections.py

# Saraksta izveide
numbers = [5, 12, 7, 20, 3]

# Iterācija
for n in numbers:
    print(f"Skaitlis: {n}")

# Filtrēšana (tikai pāra skaitļi)
even_numbers = [n for n in numbers if n % 2 == 0]
print("Pāra skaitļi:", even_numbers)

# Vārdnīca
students = {
    "Anna": 85,
    "Jānis": 92,
    "Līga": 78
}

# Iterācija pa vārdnīcu
for name, grade in students.items():
    print(f"{name}: {grade}")

# Filtrēšana (atzīmes virs 80)
good_students = {name: grade for name, grade in students.items() if grade > 80}
print("Sekmīgie studenti:", good_students)

# Kombinēšana
combined = list(zip(students.keys(), students.values()))
print("Kombinēts saraksts:", combined)