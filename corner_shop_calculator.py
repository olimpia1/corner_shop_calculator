products = ['Bubblegum', 'Toffee', 'Ice cream', 'Milk chocolate', 'Doughnut', 'Pancake']
income_per_product = [202, 118, 2250, 1680, 1075, 80]

print("Earned amount:")
for p, ipp in zip(products, income_per_product):
    print(f'{p}: ${ipp}')
print('Income: $', sum(income_per_product))

print("Staff expenses:")
staff_expenses = int(input())

print("Other expenses:")
other_expenses = int(input())
net_income = sum(income_per_product) - (staff_expenses + other_expenses)
print(f'Net income: ${net_income}')
