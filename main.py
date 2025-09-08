import os

def menu():
    print("\nSelecione o bot que deseja executar:")
    print("1 - Pedido Novo") 
    print("2 - Cadastro no Sistema TEF") 
    print("3 - Cancelamento Integral") 
    print("4 - Cancelamento Parcial")
    print("0 - Sair")

    escolha = input("Digite o número da opção: ")
    return escolha

def executar_bot(escolha):
    if escolha == "1":
        os.system("python botPedidoNovo.py")
    elif escolha == "2":
        os.system("python botCadastroSistemaTEF.py")
    elif escolha == "3":
        os.system("python botCancelamentoIntegral.py")
    elif escolha == "4":
        os.system("python botCancelamentoParcial.py")
    elif escolha == "0":
        print("Saindo...")
    else:
        print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    while True:
        opcao = menu()
        if opcao == "0":
            break
        executar_bot(opcao)
