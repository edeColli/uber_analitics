import matplotlib.pyplot as plt


def analisar(df):
    print("=== STATUS DAS CORRIDAS ===")

    contagem = df['Booking Status'].value_counts()
    print(contagem.to_string())

    fig, ax = plt.subplots(figsize=(8, 6))
    contagem.plot(kind='bar', ax=ax, color='steelblue', edgecolor='black')
    ax.set_title('Distribuição dos Status das Corridas')
    ax.set_xlabel('Status')
    ax.set_ylabel('Quantidade')
    ax.tick_params(axis='x', rotation=45)
    plt.tight_layout()
    plt.savefig('visualizacoes/status_corridas.png')
    plt.close()

    print("✅ Gráfico salvo: visualizacoes/status_corridas.png\n")
