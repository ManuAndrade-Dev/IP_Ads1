soma_renda = 0
total_pessoas = 0
mulheres_mais_3k = 0

maior_idade = None
menor_idade = None

while True:
    idade = int(input("Digite a idade: "))
    
    # Condição de parada: idade inferior a 18
    if idade < 18:
        break

    sexo = input("Digite o sexo (M/F): ").strip().upper()
    renda = float(input("Digite a renda mensal: "))

    # Acumuladores para média de renda
    soma_renda += renda
    total_pessoas += 1

    # Verificação de maior e menor idade
    if maior_idade is None or idade > maior_idade:
        maior_idade = idade
    if menor_idade is None or idade < menor_idade:
        menor_idade = idade

    # Contador de mulheres com renda > 3000
    if sexo == "F" and renda > 3000:
        mulheres_mais_3k += 1

# Exibição dos resultados finais
if total_pessoas > 0:
    media_renda = soma_renda / total_pessoas
    print(f"\nMédia de renda do grupo: R$ {media_renda:.2f}")
    print(f"Maior idade registrada: {maior_idade}")
    print(f"Menor idade registrada: {menor_idade}")
    print(f"Mulheres com renda > R$ 3.000,00: {mulheres_mais_3k}")
else:
    print("\nNenhum habitante com 18 anos ou mais foi cadastrado.")
