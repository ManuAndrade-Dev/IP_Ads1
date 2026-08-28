n = int(input("Quantos números você deseja digitar? "))

soma = 0

for i in range(n):
    num = float(input("Digite um número: "))
    soma += num

print(f"A soma de todos os números é: {soma}")
