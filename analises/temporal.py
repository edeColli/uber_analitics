import matplotlib.pyplot as plt


def analisar(df):
    print("=== ANÁLISE TEMPORAL ===")

    # Corridas por mês
    df['Mes'] = df['Date'].dt.month
    por_mes = df['Mes'].value_counts().sort_index()
    meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
    por_mes.index = [meses[i - 1] for i in por_mes.index]
    print("Corridas por mês:")
    print(por_mes.to_string())

    fig, ax = plt.subplots(figsize=(10, 5))
    por_mes.plot(kind='bar', ax=ax, color='mediumseagreen', edgecolor='black')
    ax.set_title('Corridas por Mês')
    ax.set_xlabel('Mês')
    ax.set_ylabel('Quantidade')
    ax.tick_params(axis='x', rotation=45)
    plt.tight_layout()
    plt.savefig('visualizacoes/corridas_por_mes.png')
    plt.close()

    # Corridas por hora do dia
    df['Hora'] = df['Time'].str[:2].astype(int)
    por_hora = df['Hora'].value_counts().sort_index()
    print("\nCorreidas por hora do dia:")
    print(por_hora.to_string())

    fig, ax = plt.subplots(figsize=(12, 5))
    por_hora.plot(kind='bar', ax=ax, color='mediumpurple', edgecolor='black')
    ax.set_title('Corridas por Hora do Dia')
    ax.set_xlabel('Hora')
    ax.set_ylabel('Quantidade')
    plt.tight_layout()
    plt.savefig('visualizacoes/corridas_por_hora.png')
    plt.close()

    print("✅ Gráficos salvos: corridas_por_mes.png e corridas_por_hora.png\n")
