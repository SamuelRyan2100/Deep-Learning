# Perceptron Simples em Python

Este projeto implementa um **Perceptron**, um dos modelos mais básicos de **neurônio artificial** utilizado em aprendizado de máquina.

O objetivo do código é demonstrar o funcionamento do algoritmo de treinamento do Perceptron utilizando um conjunto de dados armazenado em um arquivo CSV.

---

* **base.csv** → base de dados utilizada para treinamento
* **main.py** → arquivo principal que executa o treinamento
* **perceptron.py** → implementação das funções do algoritmo

---

## Como o algoritmo funciona

O Perceptron segue os seguintes passos:

1. Inicializa os pesos com valores aleatórios.
2. Calcula a **soma ponderada das entradas**.
3. Aplica uma **função de ativação**.
4. Calcula o erro entre a saída prevista e a saída esperada.
5. Atualiza os pesos e o bias.
6. Repete o processo até que não haja mais erro ou atinja o limite de épocas.

---

## Parâmetros utilizados

* **Taxa de aprendizagem:** 0.01
* **Bias inicial:** 0
* **Máximo de épocas:** 1000

O treinamento é executado **5 vezes**, cada uma com pesos iniciais diferentes.

---

## Como executar

### 1. Instalar dependências

```bash
pip install pandas
```

### 2. Executar o programa

Dentro da pasta `Perceptron`:

```bash
python main.py
```

---

## Saída do programa

Para cada treinamento o programa mostra:

* Pesos iniciais
* Pesos finais
* Bias final
* Número de épocas necessárias para convergência

---

## Objetivo educacional

Este projeto foi desenvolvido com fins de **estudo e compreensão do funcionamento básico de redes neurais**, especificamente do algoritmo **Perceptron**.
