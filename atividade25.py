# Crie um programa que pergunte a quantidade de um produto em estoque. 
# Se for igual a 0, exiba “Produto esgotado.” 
# Se for até 5, exiba “Estoque baixo.” 
# Caso contrário, exiba “Estoque normal.”

# Crie um programa que pergunte a quantidade de um produto em estoque.
# Se for igual a 0, exiba “Produto esgotado.”
# Se for até 5, exiba “Estoque baixo.” Caso contrário, exiba “Estoque normal.”

import random

maçã = random.randint(1, 5)
banana = random.randint(1, 15)

digitar = input("Insira o produto que deseja (Banana, Maçã): ")

if banana and maçã == 0:
    print(f"Quantidade: {maçã and banana}. Produto Esgotado.")

if banana and maçã <= 5:
    print(f"Quantidade: {maçã and banana}. Estoque baixo.")

else:
    print("Estoque normal.")
