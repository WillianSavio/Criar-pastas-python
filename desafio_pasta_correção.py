import os

nome_usuario = input("Digite o seu nome:")
nome_pasta = input("Digite o nome da pasta do cliente:").lower() #Tudo em minusculo

#Condição (Verdadeiro ou falso)
if nome_pasta or nome_usuario =="": 
    print("Nome usuário e nome da pasta devem ser preenchidos")
    continue
    
elif os.path.exists(nome_pasta):
    print(f"Olá {nome_usuario}! Infelizmente a pasta de nome {nome_pasta} já existe! Tente outra opção!!")

else:
    #os.mkdir(nome_pasta) tambném pode ser usado neste caso!
    os.makedirs(nome_pasta, exist_ok=True)
    print("Olá Sr(a) {nome_usuario}! A pasta {nome_pasta} foi criada com sucesso!")

repetir = input(f"Sr(a) {nome_usuario}, deseja criar outra pasta? Digite S").upper()

if repetir != "S":
    print(" Muito obrigado por usar nosso sistema! Até logo")
    break

