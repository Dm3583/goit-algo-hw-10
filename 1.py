import pulp

model = pulp.LpProblem("Maximize_Products", pulp.LpMaximize)

lemonade = pulp.LpVariable('Lemonade', lowBound=0, cat='Integer')
fruit_juice = pulp.LpVariable('Fruit_Juice', lowBound=0, cat='Integer')
model += lemonade + fruit_juice, "Maximize_total_Products"

model += 2 * lemonade + 1 * fruit_juice <= 100, "Water_constraint"
model += 1 * lemonade <= 50, "Sugar_constraint"
model += 1 * lemonade <= 30, "Lemon_juice_constraint"
model += 2 * fruit_juice <= 40, "Fruit_puree_constraint"

model.solve()

print("Виробляти продуктів Lemonade:", int(lemonade.varValue))
print("Виробляти продуктів Fruit_Juice:", int(fruit_juice.varValue))
print("Загальна кількість продуктів:", int(lemonade.varValue + fruit_juice.varValue))
print("Status:", pulp.LpStatus[model.status])