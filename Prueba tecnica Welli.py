# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns
import ast
from scipy.stats import spearmanr

animes=pd.read_csv(r'C:\Users\juanp\Desktop\Prueba tecnica Welli\base_prueba.csv')
print(animes.head()) #Ver el data frame
print(animes.info()) #Ver las columnas del data frame y el formato en el que vienen
animes=animes.drop_duplicates() #Eliminar filas repetidas
animes=animes.dropna(subset=['episodes']) #Quitar los animes sin cantidad de epiodios
animes['cantidad_generos']=animes['genres'].str.split(',').str.len() #Contar los generos en cada anime
animes.sort_values('cantidad_generos',ascending=False) #Ordenar el data frame en función de la cantidad de generos
print(animes.sort_values('cantidad_generos',ascending=False).iloc[0]['title']) #Tomar el titulo del anime con mas generos
print(animes['cantidad_generos'].mean()) #Calcular el promedio de la cantidad de generos
plt.figure()
sns.scatterplot(x='year',y='score',data=animes) #Grafico años vs puntuación

score_quant=animes['score'].quantile(0.75) #Calcular el percentil 75
top25=animes[animes['score']>=score_quant] #Data frame con el top 25% de los animes por puntuacion
plt.figure()
sns.scatterplot(x='year',y='score',data=top25) #Grafico años vs puntuación (top 25%) 


print(animes['year'].cov(animes['score'])) #Covarianza años vs score
print((top25['year']>=2015).mean()) #Proporcion de animes en el top 25% que se estrenaro despues de 2015



animes["studios"]=animes['studios'].apply(lambda x: ast.literal_eval(x)) #pasar los generos a una lista python
print(animes['studios'].explode().value_counts()) #Contar los elementos en dichas listas



plt.figure()
sns.histplot(data=animes,x='episodes',bins=20) #Histograma episodios por anime
print(spearmanr(animes['episodes'], animes['score'])) #Prueba de hipotesis

plt.show()