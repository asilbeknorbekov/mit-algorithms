yearly_salary=float(input("Yearly Salary:"))
portion_saved=float(input("Portion Saved:"))
cost_of_dream_home=float(input("Cost of Dream Home:"))
semi_annual_raise=float(input("Sami Annual Raise:"))
amount_saved=0
r=0.05
portion_down_payment = 0.25
months=0

down_payment=cost_of_dream_home*portion_down_payment
month_saving=yearly_salary/12*portion_saved

while amount_saved < down_payment:
    if months%6==0 and months!=0:
        month_saving=month_saving*(1+semi_annual_raise)
    amount_saved+=amount_saved*(r/12)
    amount_saved+=month_saving
    months+=1
print(months)
