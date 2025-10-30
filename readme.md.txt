# Primeiro Projeto de estudos utilizando gráficos para visualizar dados

## 1. Importação de Bibliotecas
Import pandas as pd : Importa a biblioteca pandas para manipular e analisar dados em formatado de DataFrame(tabela). Pd é o apelido padrão.

import matplotlib.pyplot as plt : Importa a biblioteca Matplotlib para criar visualizações estáticas. plt é o apelido padrão para o submódulo de plotagem.

import seaborn as sns : Importa a biblioteca Seaborn, que é construída sobre o Matplotlib e fornece gráficos estatísticos mais atraentes e complexos. sns é o apelido padrão.

import numpy as np : Importa a biblioteca NumPy para operações numéricas e matemáticas de alta performance, usada como suporte para Pandas e Matplotlib.

## 2. Configuraçãoes e Carregamento de Dados

pd.set_option('display.max_columns', None) : Define uma opção do Pandas para garantir que todas as colunas do DataFrame sejam exibidas ao usar print().

df = pd.read_csv : Carregando o arquivo e o armazena no DataFrame chamando o de df.

## 3. Análise inicial e Inspeção de Dados

print("--- Análise Inicial ---") : Imprime um cabeçalho para organizar a saída do console

print(f"Número de Linhas e Colunas: {df.shape}") : Imprime o Formato do DataFrame(df.shape), mostrando número de linhas e colunas

print("\nTipos de Dados com valores Núlos:", df.isnull().sum()) : Verificar quantos valores nulos tem em cada coluna.

print("\nTop 5 Marcas:", df['Marca'].value_counts().head(5)) : Realiza uma análise de frequência na coluna 'Marca' mostrando as 5 mais recorrentes.

print("\nEstatística Descritiva Das Variáveis Numéricas:", df.describe()) : Calcula e imprime estatísticas descritivas básicas (média, desvio padrão, mínimo, máximo, quartis)

## 4. Visualizações Gráficas

Cada gráfico é construído usando Matplotlib (plt) ou Seaborn (sns).

### 4.1. Histograma (Distribuição de Variável Contínua)

plt.figure(figsize = (10,6)) : Define o tamanho da figura(10 polegadas de largura por 6 polegadas de altura)

plt.hist(df['Qtd_Vendidos_Cod'], bins = 100, ...) : Cria o histograma da coluna Qtd_Vendidos_Cod. O argumento bins = 100 divide os dados em 100 barras, proporcionando uma visualização detalhada da distribuição.

plt.title(), plt.xlabel(), plt.ylabel() : Define o título e os rótulos dos eixos do gráfico.

plt.grid(True) e plt.show() : Adiciona uma grade para facilitar a leitura e exibe o gráfico.

### 4.2. Gráfico de Dispersão (Relação entre duas Variáveis)

plt.scatter(df['Qtd_Vendidos_Cod'], df['Preço'], ...) : Cria o gráfico de dispersão, mostrando a relação entre a Quantidade de Vendidos (eixo X) e o Preço (eixo Y).

color='#03fc03', alpha =0.6, s=30 : Define a cor dos pontos, a transparência (alpha) e o tamanho (s) para evitar sobreposição excessiva de pontos.

### 4.3. Gráfico Mapa de Calor (Correlação)

corr = df[['Preço', 'Nota', ...]].corr() : Calcula a matriz de correlação entre as variáveis selecionadas (o quão ligadas elas estão, de -1 a 1).

sns.heatmap(corr, annot=True, cmap='coolwarm') : Utiliza o Seaborn para visualizar a matriz de correlação. annot=True mostra os valores de correlação em cada célula. cmap='coolwarm' define a paleta de cores (vermelho para correlação negativa, azul para positiva).

### 4.7. Gráfico de Regressão (Análise Preditiva Simples)

sns.regplot(x='Nota', y='Preço', data=df, ...) : Cria um gráfico de dispersão com uma linha de regressão linear sobreposta. A linha estima a tendência de como o Preço se comporta à medida que a Nota aumenta.

scatter_kws e line_kws : Define as propriedades visuais dos pontos de dispersão e da linha de regressão separadamente.


