import pandas as pd
import ph3a as ph

df = pd.read_excel('base teste (2).xlsx')
print(df)
df['telefone' ] = ""
for index, row in df.iterrows():
    cnpj = row['CNPJ SACADO']
    telefone = ph.consultaDados(cnpj)
    print(type(telefone))
    try:
        tell = telefone['telefone'][0]
        print(tell)
    except:
        print("aaa")

df.to_excel("atualizado.xlsx", index=False)