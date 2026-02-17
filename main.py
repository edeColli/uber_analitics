import pandas as pd
import os

# Cria a pasta de visualizações se não existir
os.makedirs('visualizacoes', exist_ok=True)

# Carrega o dataset
print("Carregando dataset...")
df = pd.read_csv('dataset/ncr_ride_bookings.csv')
df['Date'] = pd.to_datetime(df['Date'])
print(f"Dataset carregado: {df.shape[0]} linhas e {df.shape[1]} colunas\n")

# Importa e executa cada análise
from analises import status_corridas
from analises import tipos_veiculo
from analises import temporal
from analises import valor_distancia
from analises import cancelamentos
from analises import pagamentos
from analises import avaliacoes


status_corridas.analisar(df)
tipos_veiculo.analisar(df)
temporal.analisar(df)
valor_distancia.analisar(df)
cancelamentos.analisar(df)
pagamentos.analisar(df)
avaliacoes.analisar(df)

print("\n✅ Análise concluída! Verifique a pasta 'visualizacoes'.")
