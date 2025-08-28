#importação de bibliotecas
import numpy as np
import pandas as pd
from collections import Counter

from google.colab import drive
drive.mount('/content/drive')

df = pd.read_csv('/content/CotacoesMoedasPeriodo.csv', sep = ';', encoding= 'Utf-8' ,header=None)#caminho do arquivo e arrumar a maneira como mostra na tabela

df.shape#mostra o total de linhas e colunas

df.columns = ['datas', 'codigo', 'tipo', 'simbolo', 'compra', 'venda', 'ns1', 'ns2']#altera o nome das colunas
df = df.rename(columns={'ns2': 'ns10'})#renomeia a coluna
df1 = df.drop(columns=['ns1', 'ns10'])#exclui a coluna
df2 = df1.drop(0)#exclui a primeira linha(linha 0)
df1.dtypes#mostra o tipo de variavel que apareceu na tabela
#compra e vendas estão errados pois no ingles eles utilizam . em vez da , para numeros e isso gera conflito, mostrando compra e venda como object(string)
#convertendo para o formato de datas
df1['datas'] = pd.to_datetime(df1['datas'], format='%d%m%Y')
#formatando para exibir dd/mm/aaaa
df1['datas'] =  df1['datas'].dt.strftime('%d/%m/%Y')
df1.head(23)
df1
df1['compra'] = df1['compra'].astype(str).apply(lambda x: x.replace(',', '.'))
df1['venda'] = df1['venda'].astype(str).apply(lambda x: x.replace(',', '.'))

df1['compra'] = df1['compra'].astype(float)
df1['venda'] = df1['venda'].astype(float)
df1.head(23)

df1.dtypes

df1["datas"] = pd.to_datetime(df1["datas"], format= '%d/%m/%Y')#altera o formato da data
df1

df1.dtypes

compra = df1['compra']#tabela de compras
compra

freq_absoluta = Counter(compra)#frequencia absoluta
freq_absoluta

tabela = pd.DataFrame.from_dict(freq_absoluta, orient='index')#transformando em dataframe
tabela

tabela = tabela.sort_index(ascending=True)#Colocando em ordem crescente, para colocar em ordem decescente, coloca ascending = false
tabela

#colocar os indices reais
tabela.reset_index(inplace=True)
tabela

tabela = tabela.rename(columns={'index': 'valores', 0: 'frequencia_absoluta'})
tabela

tabela['frequencia_rel'] = tabela['frequencia_absoluta']/tabela['frequencia_absoluta'].sum()
tabela

tabela['frequencia_rel_perc'] = tabela['frequencia_rel']*100
tabela

tabela['frequencia_acumulada'] = tabela['frequencia_absoluta'].cumsum()
tabela

tabela.valores.max()

tabela.valores.min()

dif = tabela['valores'].max() - tabela['valores'].min()
dif

classes = [5.3, 5.4, 5.5, 5.6, 5.7]

labels = ['5.3-5.4','5.4-5.5','5.5-5.6','5.6-5.7']

intervalos = pd.cut(x = tabela.valores, bins = classes, labels = labels, include_lowest= True)

freq_absoluta = pd.value_counts(intervalos)
freq_absoluta

frequencia_rel = pd.value_counts(intervalos, normalize = True)
frequencia_rel

dist_freq = pd.DataFrame({'Frequencia absoluta':freq_absoluta, 'Frequencia relativa': frequencia_rel})
dist_freq

dist_freq.sort_index(ascending=True, inplace = True)
dist_freq

dist_freq['freq_rel_perc'] = np.round(dist_freq['Frequencia relativa percentual']*100)
dist_freq

dist_freq['freq_acumulada'] = dist_freq['Frequencia absoluta'].cumsum()
dist_freq

import matplotlib.pyplot as plt

from matplotlib import colors
plt.hist(df1.compra, bins = 4, color = 'red')
plt.title('Histograma')
plt.xlabel('Compra')
plt.ylabel('Frequencia')
plt.show()

import seaborn as sns
sns.histplot(df1.compra, bins = 4, color = 'red')

import plotly.express as px
grafico = px.histogram(df1, x = 'compra', nbins = 4, color = 'compra')
grafico.update_layout(width=500, height = 400, title = "Histograma")
grafico.show()
