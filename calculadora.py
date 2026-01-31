import os
import time

def limpar():
    os.system("cls" if os.name == "nt" else "clear")


def painel_animado():
    painel = [
        "╔════════════════════════════╗",
        "║     PAINEL DA CALCULADORA   ║",
        "╠════════════════════════════╣",
        "║ 1 - Adição                 ║",
        "║ 2 - Subtração              ║",
        "║ 3 - Multiplicação          ║",
        "║ 4 - Divisão                ║",
        "║ 0 - Sair                   ║",
        "╚════════════════════════════╝",
    ]

    for pos in range(-30, 1):
        limpar()
        for linha in painel:
            print(" " * max(pos, 0) + linha)
        time.sleep(0.03)


def pegar_numeros():
    nums = []
    print("\nDigite os números (digite 'fim' para finalizar):")
    while True:
        entrada = input("> ")
        if entrada.lower() == "fim":
            break
        nums.append(float(entrada))
    return nums


while True:
    acesso = input("Você quer acessar a calculadora? (sim/não) ").lower()
    if acesso != "sim":
        print("Até mais 👋")
        break

    nome = input("Seu nome: ")
    idade = int(input("Sua idade: "))

    if idade < 18:
        print("Acesso negado ❌")
        continue

    painel_animado()
    opcao = input("\nEscolha uma opção: ")

    if opcao == "0":
        continue

    numeros = pegar_numeros()

    if len(numeros) < 2:
        print("Digite pelo menos 2 números.")
        continue

    if opcao == "1":
        resultado = sum(numeros)

    elif opcao == "2":
        resultado = numeros[0]
        for n in numeros[1:]:
            resultado -= n

    elif opcao == "3":
        resultado = 1
        for n in numeros:
            resultado *= n

    elif opcao == "4":
        resultado = numeros[0]
        for n in numeros[1:]:
            if n == 0:
                print("Erro: divisão por zero!")
                break
            resultado /= n
        else:
            print(f"\nResultado: {resultado}")
            continue
    else:
        print("Opção inválida.")
        continue

    print(f"\nResultado: {resultado}")

    voltar = input("\nDeseja voltar? (sim/não) ").lower()
    if voltar != "sim":
        print("Programa encerrado 🚀")
        break
