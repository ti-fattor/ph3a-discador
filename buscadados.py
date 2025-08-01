import pandas as pd
from sqlalchemy import func
import re
from DB import session, Email, Empresa, Telefone


df = pd.read_excel('ligacoes_sacados.xlsx')
print(df)
resultados = []

for index, row in df.iterrows():
    cnpj = row['CPF/CNPJ SACADO']
    print(cnpj)
    cnpjFormatado = re.sub(r'\D', '', cnpj)
    resultado = (
        session.query(
            Empresa.id.label('empresa_id'),
            Empresa.nome.label('empresa_nome'),
            Empresa.cnpj_cpf.label('cnpj'),
            func.group_concat(func.distinct(Email.email)).label('emails'),
            func.group_concat(func.distinct(Telefone.telefone)).label('telefones')
        )
        .outerjoin(Email, Email.empresa_id == Empresa.id)
        .outerjoin(Telefone, Telefone.empresa_id == Empresa.id)
        .filter(Empresa.cnpj_cpf == cnpjFormatado )
        .group_by(Empresa.id, Empresa.nome, Empresa.cnpj_cpf)
        .first()
    )

    if resultado:
        resultados.append({
            'empresa_id': resultado.empresa_id,
            'empresa_nome': resultado.empresa_nome,
            'cnpj': resultado.cnpj,
            'emails': resultado.emails,
            'telefones': resultado.telefones
        })

df_resultado = pd.DataFrame(resultados)
df_resultado.to_excel("resultado_consulta.xlsx", index=False)
