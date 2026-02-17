import matplotlib.pyplot as plt


def analisar(df):
    print("=== TIPOS DE VEÍCULO ===")

    contagem = df['Vehicle Type'].value_counts()
    print(contagem.to_string())

    fig, ax = plt.subplots(figsize=(8, 6))
    contagem.plot(kind='barh', ax=ax, color='coral', edgecolor='black')
    ax.set_title('Corridas por Tipo de Veículo')
    ax.set_xlabel('Quantidade')
    ax.set_ylabel('Tipo de Veículo')
    plt.tight_layout()
    plt.savefig('visualizacoes/tipos_veiculo.png')
    plt.close()

    print("✅ Gráfico salvo: visualizacoes/tipos_veiculo.png\n")
