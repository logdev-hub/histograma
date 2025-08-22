# ============================================================
# 📊 Construindo Histogramas com Python no Google Colab
# Exemplo prático - Administração da Produção (Peinado & Graeml)
# ============================================================

# --- Instalação das bibliotecas necessárias ---
!pip install pandas matplotlib --quiet

# --- Importações ---
import math
import pandas as pd
import matplotlib.pyplot as plt

def construir_histograma():
    # --- Amostra (Quadro 83 do livro) ---
    alturas = [
        1.85,1.89,1.79,1.69,1.86,1.65,1.65,1.69,1.62,1.72,
        1.92,1.99,1.82,1.83,1.68,1.47,1.70,1.53,1.61,1.63,
        1.59,1.90,1.79,1.84,1.68,1.76,1.51,1.80,1.74,1.55,
        1.85,1.68,1.81,1.68,1.70,1.91,1.64,1.82,1.72,1.57,
        1.82,1.93,1.80,1.76,1.77,1.62,1.73,1.63,1.65,1.55,
        1.78,1.78,1.79,1.72,1.71
    ]

    # Criar DataFrame
    df = pd.DataFrame(alturas, columns=["Altura"])

    # --- Cálculo estatístico ---
    R = df["Altura"].max() - df["Altura"].min()  # Amplitude
    n = len(df)
    K = math.ceil(1 + math.log2(n))  # Fórmula de Sturges
    H = R / K  # Intervalo de classe

    print("===== Estatísticas da Amostra =====")
    print(f"n: {n}")
    print(f"Maior valor: {df['Altura'].max():.2f} m")
    print(f"Menor valor: {df['Altura'].min():.2f} m")
    print(f"Amplitude (R): {R:.2f} m")
    print(f"Número de classes (K - Sturges): {K}")
    print(f"Intervalo de classe (H): {H:.2f} m")
    print("===================================")

    # --- Plot do histograma ---
    plt.figure(figsize=(8,5))
    plt.hist(df["Altura"], bins=K, edgecolor="black", color="skyblue")
    plt.title("Histograma de Alturas dos Funcionários")
    plt.xlabel("Altura (m)")
    plt.ylabel("Frequência")
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.show()

# Execução
construir_histograma()
