def fazer_login(usuario_salvo, senha_salva):
    tentativas = 5

    while tentativas > 0:
        login_certo = input("Digite seu login ja criado: ")
        senha_certa = input("Digite sua senha: ")

        if login_certo == usuario_salvo and senha_certa == senha_salva:
            print("Voce acessou sua conta")
            return True

        tentativas -= 1
        print("Usuario ou senha incorretos. Tente novamente.\n")

    print("Suas tentativas acabaram.")
    return False
