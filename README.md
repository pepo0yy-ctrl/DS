# Programa de Cálculo de Consumo de Energia Elétrica ⚡

## Autor
Pedro Henrique Oliveira de Abreu

## Tecnologias

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Repo-black?logo=github)
![Energia](https://img.shields.io/badge/Energia-Elétrica-yellow?logo=power-bi&logoColor=black)


## Descrição
Este programa em Python calcula o consumo mensal de energia elétrica de um aparelho e o custo correspondente, com base na potência do equipamento, tempo de uso diário e valor do kWh.

## Funcionalidades
- Solicita ao usuário:
  - Nome do aparelho
  - Potência em watts (W)
  - Tempo de uso em horas (h)
- Calcula:
  - Consumo mensal em kWh
  - Custo mensal em reais (R$), considerando o valor fixo de R$ 0,75 por kWh
- Exibe os resultados formatados.

## Fórmulas Utilizadas
- **Consumo de energia (kWh):**
  

consumo_de_energia = (pontencia * tempo) / 1000



- **Custo mensal (R$):**
  

custo_mensal = (consumo_mensal * custo_kwh)



## Exemplo de Uso
```bash
Digite o nome do aparelho: Geladeira
Digite a potência do aparelho em watts (W): 150
Digite o tempo de uso do aparelho em horas (h): 24

Aparelho: Geladeira
Consumo de energia: 108.00 kWh/mês
Custo mensal: R$ 81.00
