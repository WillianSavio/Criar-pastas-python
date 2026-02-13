
print("=== BEM VINDO AO CRIADOR DE PASTAS ===")

import os

Continuar = True

while Continuar:

    nome = input ("Qual será o nome da pasta que deseja criar? ")

    if os.path.exists(nome):
        print("=== Nome da pasta já existente ===")

    else:
        os.makedirs(nome, exist_ok=True)
        
        print("=== Pasta criada com sucesso ===")


        



    
