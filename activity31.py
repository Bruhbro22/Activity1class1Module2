medical_cause=str(input("Is it for a medical cause (Y/N): ")).strip().upper()
if medical_cause=='Y':
    print("Your allowed")
else:
    attend=int(input("Enter attendence: "))\
    
    if attend >= 75:
        print("Your allowed")
    else:
        print("Your not allowed")
    

    