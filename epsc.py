name=input("Enter employee name:")
basic=float(input("Enter basic salary:"))
hra=basic*0.20
da=basic*0.10
pf=basic*0.05
gross=basic+hra+da
net=gross-pf
print("\n---Employee Salary Details---")
print("Name:",name)
print("Basic salary:",basic)
print("HRA:",hra)
print("DA:",da)
print("PF:",pf)
print("Gross Salary:",gross)
print("Net Salary:",net)
