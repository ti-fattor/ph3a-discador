import pandas as pd
import ph3a as ph

def FltrarPlanilha():
    # Caminho para o arquivo original
    file_path = "sacados.xlsx"  # Altere se necessário

    # Carregar a aba "Titulos"
    df = pd.read_excel(file_path, sheet_name="Titulos")

    # Passo 1: Filtrar a coluna A por "APTO CHECAGEM"
    df_filtrado = df[df.iloc[:, 0] == "APTO CHECAGEM"]
    print("1", df_filtrado)
    # Passo 2: Filtrar a coluna AK (índice 36) por "Pendente / Cte - Canhoto recebido"
    df_filtrado = df_filtrado[df_filtrado.iloc[:, 36].isin(["Pendente", "Cte / Canhoto recebido"])]
    print("2", df_filtrado)
    # Passo 3: Remover duplicatas com base na coluna I (índice 8)
    df_filtrado = df_filtrado.drop_duplicates(subset=df.columns[8])

    print(df_filtrado)

    # Passo 4: Selecionar colunas I, J, L e AH (índices 8, 9, 11 e 33)
    resultado = df_filtrado.iloc[:, [8, 9, 11, 33]]

    # Passo 5: Salvar em nova planilha
    resultado.to_excel("ligacoes_sacados.xlsx", index=False)

FltrarPlanilha()
    