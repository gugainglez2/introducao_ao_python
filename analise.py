import os
import time
import json
import csv
from sys import argv
from random import random
from datetime import datetime

import requests
import pandas as pd
import seaborn as sns

URL = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.4392/dados'

try:
    response = requests.get(url=URL)
    response.raise_for_status()
except requests.HTTPError as exc:
    print("Dado não encontrado, continuando.")
    dado = None
except Exception as exc:
    print("Erro, parando a execução.")
    raise exc
else:
    dado = json.loads(response.text)[-1]['valor']

if dado:
    for _ in range(0, 10):
        data_e_hora = datetime.now()
        data = data_e_hora.strftime('%Y/%m/%d')
        hora = data_e_hora.strftime('%H:%M:%S')
        
        cdi = float(dado) + (random() - 0.5)

        arquivo_existe = os.path.exists('./taxa-cdi.csv')
        
        with open(file='./taxa-cdi.csv', mode='a', encoding='utf8') as fp:
            if not arquivo_existe:
                fp.write('data,hora,taxa\n')
            fp.write(f'{data},{hora},{cdi}\n')
        
        time.sleep(1)

    print("Extração concluída com sucesso.")

    try:
        df = pd.read_csv('./taxa-cdi.csv')

        sns.set_theme(style="whitegrid")
        grafico = sns.lineplot(x=df['hora'], y=df['taxa'])
        grafico.set_xticklabels(labels=df['hora'], rotation=90)
        
        nome_grafico = argv[1] if len(argv) > 1 else "grafico_cdi"
        
        grafico.get_figure().savefig(f"{nome_grafico}.png")
        print(f"Gráfico '{nome_grafico}.png' gerado com sucesso.")

    except IndexError:
        print("Erro: Você esqueceu de passar o nome do gráfico como parâmetro.")
    except Exception as e:
        print(f"Erro ao gerar o gráfico: {e}")