# usuario = input("Digite o seu usuário: ")
# senha = int(input("Digite a sua senha: "))
# if usuario == "admin" and senha == 1234:
#   print(f"Bem-vindo {usuario}!")
#   idade= int(input("Digite a sua idade: "))
#   match idade:
#     case 18:
#      print("Você é maior de idade!")
#     case 17:
#       print("Você é menor de idade!")
#     case _:
#       print("Não sei qual a sua classificação!")
      
# else:
#   if usuario != "admin":
#     print("Usuário incorreto!")
#   elif senha != 1234:
#     print("Senha incorreta!")
#   else:
#     print("Usuário e senha incorreta!")
usuario = input("Digite seu usuário: ")
senha = int(input("Digite a sua senha: "))
print(f"Bem-vindo {usuario}!" if usuario == "admin" and senha == 1234 else "Usuário ou senha incorretos!")