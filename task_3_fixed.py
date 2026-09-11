hourly_wage = 35000
normal_hours = 160
worked_hours = 150
overtime_rate = 1.5
tax_rate = 0.12

paid_normal_hours = min(worked_hours, normal_hours)
overtime_hours = max(0, worked_hours - normal_hours)
normal_pay = paid_normal_hours * hourly_wage
overtime_pay = overtime_rate * overtime_hours * hourly_wage
gross_salary = normal_pay + overtime_pay
tax_amount = gross_salary * tax_rate
net_salary = gross_salary - tax_amount

print("="*30)
print(f"Paid normal hours: {paid_normal_hours}")
print(f"Overtime hours: {overtime_hours}")
print(f'Normal pay: {normal_pay:,.2f}')
print(f'Overtime pay: {overtime_pay:,.2f}')
print(f'Gross salary: {gross_salary:,.2f}')
print(f'Tax: -{tax_amount:,.2f}')
print('='*30)
print(f'Net salary: {net_salary:,.2f}')