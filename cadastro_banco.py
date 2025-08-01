import pandas as pd
import DB 
import re
#1 = Amanda Pagliatto                    
#2 = BRUNA CARDOZO RIBEIRO DA SILVA      
#3 = Ingrid Gabrielle Rissato dos Santos 
#4 = Marcela dos Santos Coelho           
#5 = Maria Cecília Silva Santos          
#6 = Nicoli da Silva Azevedo             
#7 = Vitória de Souza Pimentel Tartari

def valida_adiciona_email(empresa_id,email):
    empresa = DB.session.get(DB.Empresa, empresa_id)
    email_existente = {e.email for e in empresa.emails}
    if email not in email_existente:
        novo_email = DB.Email(
            email = email,
            empresa_id = empresa_id
        )
        DB.session.add(novo_email)
        DB.session.commit()
        
        
def valida_adiciona_telefone(empresa_id,telefone):
    empresa = DB.session.get(DB.Empresa, empresa_id)
    telefones_existentes = {t.telefone for t in empresa.telefones}
    if telefone not in telefones_existentes:
        novo_telefone = DB.Telefone(
            telefone = telefone,
            empresa_id = empresa_id
        )
        DB.session.add(novo_telefone)
        DB.session.commit()
    

    
def valida_adiciona_empresa(nome, tipoDocumento,cnpjFormatado):
    empresa_existente = DB.session.query(DB.Empresa).filter_by(cnpj_cpf=cnpjFormatado).first()
    if not empresa_existente:
        nova_empresa = DB.Empresa(
                    nome=nome,
                    tipo_documento=tipoDocumento,
                    cnpj_cpf=cnpjFormatado
                ) 
        DB.session.add(nova_empresa)
        DB.session.commit()
        return {'status':'Sucesso', 'mensagem':'Empresa Cadastrada com sucesso!', 'empresa_id':nova_empresa.id}
    else:
        
        return {'status':'Existente', 'mensagem':'Empresa já existe no banco!', 'empresa_id':empresa_existente.id}

def pega_dados_planilha():
    file_path ='Cedentes.xlsx'
    df = pd.read_excel(file_path)
    contador = 0
    for index, row in df.iterrows():
        print(f'Validador, {contador}')
        contador +=1
        #Pega informacoes da linha da planilha e separa por variavel
        tel_existe = True
        email_existe = True
        nome = row['NOME']
        cnpj = row['CPF/CNPJ']
        if pd.isna(nome) or pd.isna(cnpj):
            continue
        email = row['EMAIL']
        telefone = row['TELEFONE']
        cnpjFormatado = re.sub(r'\D', '', cnpj)
        print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
        print(f"##### EMPRESA {nome}, cnpj {cnpj}, emais {email}, telefones {telefone}")

        # Valida se tem o telefone e email na planilha para
        if pd.isna(telefone):
            tel_existe = False
        else: 
            listaTelefone = list(dict.fromkeys(re.sub(r'[()\s-]', '', t) for t in telefone.split(',') if re.sub(r'[()\s-]', '', t).strip()))
        if pd.isna(email):
            email_existe = False
        else: 
            listaEmail = list(dict.fromkeys(email.strip() for email in email.split(';') if email.strip()))
        
        print(f"email: {email_existe}, cell {tel_existe}")
        # Valida se é CPF ou CNPj
        match len(cnpjFormatado):
            case 11:
                tipoDocumento = DB.TipoDocumento.PF
            case 14:
                tipoDocumento = DB.TipoDocumento.PJ
            
        status = valida_adiciona_empresa(nome,tipoDocumento,cnpjFormatado)
        if status['status'] == 'Existente':
            print("EMPRESA EXISTE")
        else:
            empresa_id = status['empresa_id']
            if tel_existe:
                for telefone in listaTelefone:
                    print(empresa_id,telefone)
                    valida_adiciona_telefone(empresa_id,telefone)
            if email_existe:
                for email in listaEmail:
                    print(empresa_id,email)
                    valida_adiciona_email(empresa_id,email)
        

pega_dados_planilha()
            
 