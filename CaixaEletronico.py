print("Vamos começar a trabalhar em uma calculadora de notas, forneça os dados solicitados.\n")

valorSaque = int(input("Informe qual o valor do saque que deseja efetuar, no momento nosso caixa tem notas de R$50,00 e R$10,00 disponíveis."))
notas50 = valorSaque // 50
restoSaque = valorSaque % 50
notas10 = restoSaque //10
restoSaqueFinal = restoSaque % 10
print(f"Você solicitou um saque de R$ {valorSaque:.2f}")
print("Você irá receber",notas50,"notas de R$50.00")
print("Você irá receber",notas10,"notas de R$10.00")
print(f"Não é possível sacar R$ {restoSaqueFinal:.2f}")