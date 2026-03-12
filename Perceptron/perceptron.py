import random

# inicializar os pesos com valores aleatórios entre 0 e 1
def inicializar_pesos():
    w1 = random.random()
    w2 = random.random()
    w3 = random.random()
    return [w1,w2,w3]

# calcula o valor de z = soma ponderada das entradas
def calcular_z(entradas, pesos, bias):
    z = 0
    for i in range(len(pesos)):
        z += entradas[i] * pesos[i]
    z += bias
    return z

# função de ativação
# retorna 1 se z>=0 e retorna 0 se z<0
def funcao_ativacao(z):
    if z >= 0:
        return 1
    else:
        return -1

# calcula o erro entre a saída esperada e a saída do modelo
def calcular_erro(y_real, y_pred):
    return y_real-y_pred

# atualiza os pesos utilziando as diretrizes do Perceptron
def atualizar_pesos(pesos, entradas, erro, taxa_de_aprendizado):
    for i in range(len(pesos)):
        pesos[i] = pesos[i] + taxa_de_aprendizado * erro * entradas[i]
    return pesos

# executa o treinamento do Perceptron
# executa o treinamento do Perceptron
# executa o treinamento do Perceptron
def treinar_perceptron(X, y, pesos, bias, taxa_de_aprendizado):
    epocas = 0
    erro_total = True
    max_epocas = 1000
    
    while erro_total and epocas < max_epocas:
        erro_total = False
        epocas += 1

        for i in range(len(X)):
            entradas = X[i]

            z = calcular_z(entradas, pesos, bias)
            y_pred = funcao_ativacao(z)

            erro = calcular_erro(y[i], y_pred)

            if erro != 0:
                pesos = atualizar_pesos(pesos, entradas, erro, taxa_de_aprendizado)

                # atualização do bias
                bias = bias + taxa_de_aprendizado * erro

                erro_total = True
                
    return pesos, bias, epocas