'''a company needs a program that reads employee names and their basic salary.
The program should:calculate total salary including HRA(20%) and DA(10%).
stop taking input when the user types "stop". display each employee's totalsalary at the end.'''
employees={}
while True:
    name=input("enter employee name(or type 'stop' to finish):")
    if name.lower()=="stop":
        break
    salary=float(input("enter basic salary:"))
    hra=0.20*salary
    da=0.10*salary
    total=salary+hra+da
    
    employees[name]=total

print("\n--- employee total salary details---")
for name,total in employees.items():
    print(f"{name}: ₹{total:2f}")