import matplotlib.pyplot as plt


def analisar(df):
    print("=== MÉTODOS DE PAGAMENTO ===")

    metodos = df['Payment Method'].dropna().value_counts()
    print(metodos.to_string())

    fig, ax = plt.subplots(figsize=(8, 8))
    metodos.plot(kind='pie', ax=ax, autopct='%1.1f%%', startangle=90)
    ax.set_title('Distribuição dos Métodos de Pagamento')
    ax.set_ylabel('')
    plt.tight_layout()
    plt.savefig('visualizacoes/metodos_pagamento.png')
    plt.close()

    print("✅ Gráfico salvo: metodos_pagamento.png\n")
