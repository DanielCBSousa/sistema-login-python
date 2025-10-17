import json
import hashlib
import os

ARQUIVO = 'usuarios.json'

def carregar_usuarios():
    if not os.path.exists(ARQUIVO):
        return {}
    with open(ARQUIVO, 'r') as f:
        return json.load(f)

def salvar_usuarios(usuarios):
    with open(ARQUIVO, 'w') as f:
        json.dump(usuarios, f, indent=4)

def criptografar_senha(senha):
    return hashlib.sha256(senha.encode()).hexdigest()

def cadastrar():
    usuarios = carregar_usuarios()
    email = input("Digite seu e-mail: ")
    if email in usuarios:
        print("E-mail já cadastrado!")
        return
    nome = input("Digite seu nome: ")
    senha = input("Crie uma senha: ")
    usuarios[email] = {
        "nome": nome,
        "senha": criptografar_senha(senha)
    }
    salvar_usuarios(usuarios)
    print("Cadastro realizado com sucesso!")

def login():
    usuarios = carregar_usuarios()
    email = input("Digite seu e-mail: ")
    senha = input("Digite sua senha: ")
    senha_cripto = criptografar_senha(senha)
    if email in usuarios and usuarios[email]['senha'] == senha_cripto:
        print(f"Bem-vindo, {usuarios[email]['nome']}!")
    else:
        print("E-mail ou senha incorretos!")

def menu():
    while True:
        print("\n=== Sistema de Login e Cadastro ===")
        print("1. Cadastrar")
        print("2. Login")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            login()
        elif opcao == "3":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida!")

menu()

