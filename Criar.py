from getpass import getpass


login_usuario = input("Crie seu login: ")
while not login_usuario.endswith("@gmail.com"):
    print("Erro: O login deve ser um endereço Gmail (ex: seuemail@gmail.com).")
    login_usuario = input("Por favor, crie seu login novamente: ")
senha_usuario = getpass("Crie sua senha: ")
print("Login criado com sucesso!")

usuario_salvo = login_usuario
senha_salva = senha_usuario