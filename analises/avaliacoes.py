import matplotlib.pyplot as plt


def analisar(df):
    print("=== AVALIAÇÕES ===")

    # Filtra apenas corridas com avaliações válidas
    df_avaliacoes = df.dropna(subset=['Driver Ratings', 'Customer Rating'])

    # Médias gerais
    media_motorista = df_avaliacoes['Driver Ratings'].mean()
    media_cliente = df_avaliacoes['Customer Rating'].mean()
    print(f"Média de avaliação dos motoristas: {media_motorista:.2f}")
    print(f"Média de avaliação dos clientes: {media_cliente:.2f}")

    # Distribuição das avaliações dos motoristas
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    df_avaliacoes['Driver Ratings'].value_counts().sort_index().plot(
        kind='bar', ax=axes[0], color='steelblue', edgecolor='black'
    )
    axes[0].set_title('Distribuição das Avaliações dos Motoristas')
    axes[0].set_xlabel('Nota')
    axes[0].set_ylabel('Quantidade')
    axes[0].tick_params(axis='x', rotation=0)

    df_avaliacoes['Customer Rating'].value_counts().sort_index().plot(
        kind='bar', ax=axes[1], color='mediumseagreen', edgecolor='black'
    )
    axes[1].set_title('Distribuição das Avaliações dos Clientes')
    axes[1].set_xlabel('Nota')
    axes[1].set_ylabel('Quantidade')
    axes[1].tick_params(axis='x', rotation=0)

    plt.tight_layout()
    plt.savefig('visualizacoes/avaliacoes.png')
    plt.close()

    print("✅ Gráfico salvo: avaliacoes.png\n")
