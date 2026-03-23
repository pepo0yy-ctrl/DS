# Programa de cálculo de consumo de energia elétrica
# Autor: Pedro Henrique Oliveira de Abreu

# Entrada de dados
nome = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência do aparelho em watts (W): "))
tempo = float(input("Digite o tempo de uso do aparelho em horas (h): "))
custo_kwh = float(0.75)

# Cálculo do consumo de energia em kWh
consumo_kwh = (potencia * tempo) / 1000

# Cálculo do custo total
custo_mensal = consumo_kwh * custo_kwh


# Saida dos resultados
print(f"Aparelho: {nome}")
print(f"Consumo de energia: {consumo_kwh:.2f} kWh/mês")
print(f"Custo mensal: R$ {custo_mensal:.2f}")
