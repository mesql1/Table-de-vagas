import requests
import os
from dotenv import load_dotenv
import json
import pandas as pd

with open('dados.json', 'w') as ds:
    pass

limite = int(input('Informe quantas páginas deseja checar: '))

load_dotenv()
APP_KEY = os.getenv('APP_KEY')
APP_ID = os.getenv('APP_ID')

all_vagas = []
i = 1

while True:
    print(f'CHECANDO PÁGINA {i}...')
    url = f'https://api.adzuna.com/v1/api/jobs/br/search/{i}?app_id={APP_ID}&app_key={APP_KEY}'

    try:
        r = requests.get(url)
        dados = r.json()
        lista_vagas = dados.get('results', [])

        if not lista_vagas:
            print('ENCERRANDO COLETA DE VAGAS. NAO HA MAIS VAGAS.')
            break
        
        all_vagas.extend(lista_vagas)
        
        if i >= limite:
            print(f"LIMITE DE {i} PÁGINAS ALCANÇADO")
            break
        
        i+=1

    except requests.exceptions.RequestException as e:
        print(f"ERRO: {e}")
        break
    except Exception as e:
        print(f"ERRO: {e}")
        break

if all_vagas:
    with open('dados.json', 'w', encoding='utf-8') as ds:
        json.dump(all_vagas, ds)


    titulos = [vaga.get('title') for vaga in all_vagas]
    descricao = [vaga.get('descriptions') for vaga in all_vagas]
    empresa = [vaga.get('company', {}).get('display_name') for vaga in all_vagas]
    link = [vaga.get('redirect_url') for vaga in all_vagas]

    df = pd.DataFrame(
            {
                'Vaga':titulos,
                'Descrição':descricao,
                'Empresa':empresa,
                "URL":link
            }
        )
    
    df.to_excel('dados.xlsx', index=True, engine='openpyxl')