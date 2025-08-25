import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    matriz = np.array(list)
    matriz_separada = np.reshape(matriz, (3,3))

    calculations = {
        'mean': [matriz_separada.mean(axis=0).tolist(), matriz_separada.mean(axis=1).tolist(), matriz_separada.mean().item()],
        'variance': [matriz_separada.var(axis=0).tolist(), matriz_separada.var(axis=1).tolist(), matriz_separada.var().item()],
        'standard deviation': [matriz_separada.std(axis=0).tolist(), matriz_separada.std(axis=1).tolist(), matriz_separada.std().item()],
        'max': [matriz_separada.max(axis=0).tolist(), matriz_separada.max(axis=1).tolist(), matriz_separada.max().item()],
        'min': [matriz_separada.min(axis=0).tolist(), matriz_separada.min(axis=1).tolist(), matriz_separada.min().item()],
        'sum': [matriz_separada.sum(axis=0).tolist(), matriz_separada.sum(axis=1).tolist(), matriz_separada.sum().item()]
    }

    return calculations