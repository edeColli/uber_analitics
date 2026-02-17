import matplotlib.pyplot as plt


def analisar(df):

    print("=== VALOR E DISTÂNCIA POR TIPO DE VEÍCULO ===")

    # Filtra apenas corridas com dados válidos
    df_valido = df.dropna(subset=['Booking Value', 'Ride Distance', 'Vehicle Type'])

    # Valor médio por tipo de veículo
    valor_medio = df_valido.groupby('Vehicle Type')['Booking Value'].mean().sort_values()
    print("Valor médio por tipo de veículo:")
    print(valor_medio.round(2).to_string())

    fig, ax = plt.subplots(figsize=(10, 6))
    valor_medio.plot(kind='barh', ax=ax, color='goldenrod', edgecolor='black')
    ax.set_title('Valor Médio das Corridas por Tipo de Veículo')
    ax.set_xlabel('Valor Médio')
    ax.set_ylabel('Tipo de Veículo')
    plt.tight_layout()
    plt.savefig('visualizacoes/valor_medio_veiculo.png')
    plt.close()

    # Distância média por tipo de veículo
    distancia_media = df_valido.groupby('Vehicle Type')['Ride Distance'].mean().sort_values()
    print("\nDistância média por tipo de veículo:")
    print(distancia_media.round(2).to_string())

    fig, ax = plt.subplots(figsize=(10, 6))
    distancia_media.plot(kind='barh', ax=ax, color='teal', edgecolor='black')
    ax.set_title('Distância Média das Corridas por Tipo de Veículo')
    ax.set_xlabel('Distância Média (km)')
    ax.set_ylabel('Tipo de Veículo')
    plt.tight_layout()
    plt.savefig('visualizacoes/distancia_media_veiculo.png')
    plt.close()

    print("✅ Gráficos salvos: valor_medio_veiculo.png e distancia_media_veiculo.png\n")
