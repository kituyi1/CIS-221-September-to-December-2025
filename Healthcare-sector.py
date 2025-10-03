
patient_record = ("Alice Smith", 45, "120/80", 72)
print("1. Patient Record Tuple:\n", patient_record)

patient_age = patient_record[1]
patient_heart_rate = patient_record[3]
print(f"\n2. Patient Age: {patient_age}, Patient Heart Rate: {patient_heart_rate}")


print("\n3. Suitability of Tuples for Patient Vitals:")
print("Tuples are **immutable**, meaning their content cannot be changed after creation. This is essential for medical records where historical vitals must not be accidentally modified to maintain data integrity and a clear audit trail. New readings should be stored as new, separate tuples.")


patient_list = list(patient_record)
print("\n4a. Converted to List:\n", patient_list)
new_heart_rate = 78
patient_list[3] = new_heart_rate
print("\n4b. List After Heart Rate Update:\n", patient_list)
updated_patient_record = tuple(patient_list)
print("\n4c. Converted Back to Tuple:\n", updated_patient_record)

patients_data = (
    ("Bob Johnson", 60, "135/85", 65),
    ("Charlie Brown", 22, "110/70", 80),
    ("Diana Prince", 35, "115/75", 70),
    ("Ethan Hunt", 50, "130/80", 68),
    ("Fiona Glen", 40, "125/80", 75)
)
all_names = [patient[0] for patient in patients_data]
print("\n5. Extracted Patient Names:\n", all_names)