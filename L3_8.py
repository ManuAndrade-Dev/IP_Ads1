inicio = int(input("Digite o número inicial: "))
fim = int(input("Digite o número final: "))

print(f"Números primos entre {inicio} e {fim}:")

for num in range(inicio, fim + 1):
    if num > 1:
        eh_primo = True
        for i in range(2, num):
            if num % i == 0:
                eh_primo = False
                break
        if eh_primo:
            print(num)
