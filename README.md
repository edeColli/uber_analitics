# Análise Exploratória de Dados - Uber NCR Ride Bookings

## Descrição
Este projeto realiza uma Análise Exploratória de Dados (AED) sobre o conjunto de dados
de corridas da Uber na região NCR (National Capital Region), disponibilizado no Kaggle.
O objetivo é compreender padrões de utilização do serviço, variações temporais,
características das corridas e comportamento dos usuários.

## Dataset
- **Fonte:** Kaggle - uber-ride-analytics-dashboard
- **Arquivo:** ncr_ride_bookings.csv
- **Tamanho:** 150.000 registros e 21 colunas
- **Período:** 2024

## Tecnologias Utilizadas
- Python 3.11
- pandas - manipulação e análise de dados
- matplotlib - geração de gráficos
- seaborn - visualizações estatísticas

## Estrutura do Projeto
```
uber_analitics/
├── dataset/
│   └── ncr_ride_bookings.csv
├── visualizacoes/
│   └── (gráficos gerados pela análise)
├── analises/
│   ├── __init__.py
│   ├── status_corridas.py
│   ├── tipos_veiculo.py
│   ├── temporal.py
│   ├── valor_distancia.py
│   ├── cancelamentos.py
│   ├── pagamentos.py
│   └── avaliacoes.py
└── main.py
```

## Análises Realizadas
1. **Status das corridas:** distribuição entre corridas concluídas, canceladas e incompletas
2. **Tipos de veículo:** quais categorias são mais utilizadas pelos usuários
3. **Análise temporal:** horários e meses com maior volume de corridas
4. **Valor e distância:** comparativo médio entre os tipos de veículo
5. **Cancelamentos:** principais motivos de cancelamento por clientes e motoristas
6. **Métodos de pagamento:** distribuição entre as formas de pagamento utilizadas
7. **Avaliações:** distribuição e média das notas de motoristas e clientes

## Como Executar
1. Clone ou extraia o projeto
2. Crie e ative um ambiente virtual:
```
   python -m venv venv
   venv\Scripts\activate
```
3. Instale as dependências:
```
   pip install pandas matplotlib seaborn
```
4. Execute a análise:
```
   python main.py
```
5. Os gráficos serão salvos automaticamente na pasta `visualizacoes/`

## Possíveis Aplicações em IA
- **Classificação:** prever se uma corrida será concluída, cancelada ou incompleta
- **Regressão:** estimar o valor de uma corrida com base na distância e tipo de veículo
- **Clusterização:** agrupar clientes por padrão de uso do serviço