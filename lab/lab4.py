has_fever = input("\nDo you have fever? (yes/no): ").lower()
has_cough = input("Do you have cough? (yes/no): ").lower()

if has_fever == "yes" and has_cough == "yes":
    print("Diagnosis: Flu")
else:
    print("Diagnosis: Unknown or mild illness")