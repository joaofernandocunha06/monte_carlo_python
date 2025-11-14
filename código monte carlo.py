import random
import math
import matplotlib.pyplot as plt
import multiprocessing

class AproximaPi:
    def __init__(self, num_pontos):
        self.num_pontos = num_pontos

    def pi_aproach(self):
        circulo = 0
        for _ in range(self.num_pontos):
            x = random.uniform(0, 1)
            y = random.uniform(0, 1)
            if math.sqrt(x**2 + y**2) <= 1:
                circulo += 1
        return circulo

def worker(num_pontos):
    simulacao = AproximaPi(num_pontos)
    return simulacao.pi_aproach()

if __name__ == "__main__":
    total_pontos = 400_000_000
    num_processos = 5
    pontos_por_processo = total_pontos // num_processos

    with multiprocessing.Pool(processes=num_processos) as pool:
        resultados = pool.map(worker, [pontos_por_processo] * num_processos)

    total_circulo = sum(resultados)
    pi_aproximado = (total_circulo / total_pontos) * 4
    print(f"Valor aproximado de π: {pi_aproximado:.15f}")

    #Gráfico simplificado com 10 mil amostras por conta de limitações do 
    #400 milhões de pontos é demais para o programa
    
    amostra = 40_000
    dentro_x, dentro_y, fora_x, fora_y = [], [], [], []

    for _ in range(amostra):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if math.sqrt(x**2 + y**2) <= 1:
            dentro_x.append(x)
            dentro_y.append(y)
        else:
            fora_x.append(x)
            fora_y.append(y)

    plt.figure(figsize=(6, 6))
    plt.scatter(dentro_x, dentro_y, color='green', s=2)
    plt.scatter(fora_x, fora_y, color='red', s=2)
    circulo = plt.Circle((0, 0), 1, color='blue', fill=False)
    plt.gca().add_patch(circulo)
    plt.axis('equal')
    plt.title(f"Simulação de Monte Carlo - π ≈ {pi_aproximado:.6f}")
    plt.show()