import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('clientes-v3-preparado.csv')
print(df.head().to_string())

# Histograma
plt.hist(df['salario'])
plt.show()

# Histograma - Parâmetros
plt.figure(figsize = (10,6))
plt.hist(df['salario'], bins = 100, color = 'green', alpha = 0.8)
plt.title('Histograma - Distribuição de Salários')
plt.xlabel('Salario')
plt.xticks(ticks=(0, int(df['salario'].max())+2000, 2000))
plt.xlabel('Frequência')
plt.grid(True)
plt.show()

# Múltiplos gráfiocos
plt.figure(figsize = (10,6))
plt.subplot(2,2,1) # 2 Linhas, 2 Colunas, 1° Gráfico
# Gráfico de Dispersão
plt.scatter(df['salario'], df['salario'])
plt.title('Dispersão - Salário e Salário')
plt.xlabel('Salario')
plt.ylabel('Salario')

plt.subplot(1,2,2) # 1 linha, 2 Colunas, 2° Gráfico
plt.scatter(df['salario'], df['anos_experiencia'], color='#5883a8', alpha = 0.6, s=30) # Cor hexadecimal online
plt.title('Dispersão - Idade e Anos de Experiencia')
plt.xlabel('Salario')
plt.ylabel('Anos de Experiência')

# Mapa de Calor
corr = df[['salario', 'anos_experiencia']].corr()
plt.subplot(2,2,3) # 1 Linhas, 2 Colunas, 1° Gráfico
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlação Salário e Idade')

plt.tight_layout()
plt.show()