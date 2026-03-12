import pandas as pd
from perceptron import *

# taxa de aprendizagem
taxa_de_aprendizado = 0.01

# bias inicial
bias = 0

# ler o csv
dados = pd.read_csv("base.csv")

# separando entradas e saídas
X = dados.iloc[:, 1:4].values
y = dados.iloc[:, 4].values

print("\nRESULTADOS DOS TREINAMENTOS \n")

for i in range(5):

    print(f"Treinamento {i+1}\n ")

    # pesos iniciais aleatórios
    pesos = inicializar_pesos()
    pesos_iniciais = pesos.copy()

    print("Pesos iniciais:")
    print(f"W1 = {pesos_iniciais[0]:.4f}")
    print(f"W2 = {pesos_iniciais[1]:.4f}")
    print(f"W3 = {pesos_iniciais[2]:.4f}")

    # treinamento
    pesos_finais, bias_final, epocas = treinar_perceptron(
        X, y, pesos, bias, taxa_de_aprendizado
    )

    print("\nPesos finais:")
    print(f"W1 = {pesos_finais[0]:.4f}")
    print(f"W2 = {pesos_finais[1]:.4f}")
    print(f"W3 = {pesos_finais[2]:.4f}")

    print(f"\nBias final = {bias_final:.4f}")
    print(f"Número de épocas = {epocas}\n")