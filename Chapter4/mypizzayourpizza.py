pizzas=["pepperoni","mushroom","cheese"]
friendpizza=pizzas[:]
pizzas.append("pineapple")
friendpizza.append("mango")
print("My favourite pizzas are",end="\t")
for i in pizzas:
    print(i)
