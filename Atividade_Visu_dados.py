import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

pd.set_option('display.max_columns', None)

df = pd.read_csv('C:/Users/Neon/PycharmProjects/ecommerce_estatistica.csv')

print("\n--- Análise Inicial ---")
print(f"Número de Linhas e Colunas: {df.shape}")
print("\nTipos de Dados com valores Núlos:", df.isnull().sum())
print("\nTop 5 Marcas:", df['Marca'].value_counts().head(5))
print("\nEstatística Descritiva Das Variáveis Numéricas:", df.describe())


# *1 Histograma
plt.figure(figsize = (10,6))
plt.hist(df['Qtd_Vendidos_Cod'], bins = 100, color='green', alpha = 0.8)
plt.title('Histograma: Distruição de Vendidos')
plt.xlabel('Quantidade de Vendidos')
plt.ylabel('Frequência')
plt.grid(True)
plt.show()

# *2 Gráfico de Dispersão
plt.figure(figsize = (10,6))
plt.scatter(df['Qtd_Vendidos_Cod'], df['Preço'], color='#03fc03', alpha =0.6, s=30)
plt.title('Dispersão: Relação Entre Vendas e preço')
plt.xlabel('Quantidade de Vendidos')
plt.ylabel('Preço')
plt.show()

# *3 Gráfico Mapa de calor
plt.figure(figsize = (10,6))
corr = df[['Preço', 'Nota', 'N_Avaliações', 'Desconto']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlação de Marca')
plt.show()

#  *4 Gráfico de Barras
genero_counts = df['Gênero'].value_counts().head(5)
plt.figure(figsize=(10, 6))
sns.barplot(x=genero_counts.index, y=genero_counts.values, palette='viridis', hue=genero_counts.index, legend=False)
plt.title('Distribuição por Gênero')
plt.xlabel('Gênero')
plt.ylabel('Nº de Produtos')
plt.show()

# *5 Gráfico de Pizza
top_5_marcas = df['Marca'].value_counts().head(5)
plt.figure(figsize=(10, 6))
plt.pie(top_5_marcas.values, labels=top_5_marcas.index, autopct='%.1f%%', startangle=90)
plt.title('Distribuição das 5 Principais Marcas')
plt.show()

# *6 Gráfico de Densidade
plt.figure(figsize=(10, 6))
sns.kdeplot(df['Preço'], fill=True, color='#1A5A99', alpha=0.6, linewidth=2)
plt.title('Distribuição de Densidade dos Preços')
plt.xlabel('Preço')
plt.ylabel('Densidade')
plt.grid(axis='y', linestyle='--')
plt.show()


# *8 Gráfico de Regressão
plt.figure(figsize=(10, 6))

sns.regplot(x='Nota', y='Preço', data=df,
            scatter_kws={'alpha': 0.6, 'color': '#1A5A99'},
            line_kws={'color': '#FF9800'})
plt.title('Regressão: Preço vs. Nota (Qualidade Percebida)')
plt.xlabel('Nota do Produto (0.0 a 5.0)')
plt.ylabel('Preço (R$)')
plt.grid(True, linestyle='--')
plt.show()