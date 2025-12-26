fit=input("are you medicaly fit to ttake the exams?(yes/no): ").strip().lower()
attendence=float(input("enter your attendence percentage: "))
if fit=="y":
    if attendence>70:
        print("student is eligible to take the exam")
    else:
        print("student uneligible for exam due to low percentage")
else:
    print("student is medically unfit to take the exam")