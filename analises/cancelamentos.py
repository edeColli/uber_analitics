import matplotlib.pyplot as plt


def analisar(df):
    print("=== MOTIVOS DE CANCELAMENTO ===")

    # Cancelamentos pelo cliente
    motivos_cliente = df['Reason for cancelling by Customer'].dropna().value_counts()
    print("Motivos de cancelamento pelo cliente:")
    print(motivos_cliente.to_string())

    fig, ax = plt.subplots(figsize=(10, 6))
    motivos_cliente.plot(kind='barh', ax=ax, color='tomato', edgecolor='black')
    ax.set_title('Motivos de Cancelamento pelo Cliente')
    ax.set_xlabel('Quantidade')
    ax.set_ylabel('Motivo')
    plt.tight_layout()
    plt.savefig('visualizacoes/cancelamentos_cliente.png')
    plt.close()

    # Cancelamentos pelo motorista
    motivos_motorista = df['Driver Cancellation Reason'].dropna().value_counts()
    print("\nMotivos de cancelamento pelo motorista:")
    print(motivos_motorista.to_string())

    fig, ax = plt.subplots(figsize=(10, 6))
    motivos_motorista.plot(kind='barh', ax=ax, color='salmon', edgecolor='black')
    ax.set_title('Motivos de Cancelamento pelo Motorista')
    ax.set_xlabel('Quantidade')
    ax.set_ylabel('Motivo')
    plt.tight_layout()
    plt.savefig('visualizacoes/cancelamentos_motorista.png')
    plt.close()

    print("✅ Gráficos salvos: cancelamentos_cliente.png e cancelamentos_motorista.png\n")
