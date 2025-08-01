import requests
import DB
import pandas

#'27.352.288/0001-10'
login = '27352288000110'
#IP autorizado: 0.0.0.0/0
token = 'f92c188d4b269f40e215c47389edbde8'
idcrm = ""
def ApagarContatos():
    url = "https://fattorcredimercantil.intelbrasvoice.com.br/api.php"
    json = {
        "acao":'deletediscador',
        "idcampanha":'157',
        "login":'27.352.288/0001-10',
        "token":'f92c188d4b269f40e215c47389edbde8',

    }

    headers = {
    "Content-Type": "application/json"
    }


    resposta = requests.post(url, json=json, headers=headers)

    print(resposta.status_code)
    print(resposta.text)

def InserirContatos(IdCampanha,nome,ddd,numero,cedente,nf,valornf):
    url = "https://fattorcredimercantil.intelbrasvoice.com.br/api.php"
    json = {
        "acao":'insert',
        "idcampanha":IdCampanha,
        "login":'27.352.288/0001-10',
        "token":'f92c188d4b269f40e215c47389edbde8',
        "cliente":nome,
        "ddd1":ddd,
        "tel1":numero,
        'gen1':cedente,
        'gen2':nf,
        'gen3':valornf
    }

    headers = {
    "Content-Type": "application/json"
    }
    resposta = requests.post(url, json=json, headers=headers)
    print(resposta.status_code)
    print(resposta.text)
    print(f"adicionado {nome}")


df = pandas.read_excel('base teste (2).xlsx')

for index, row in df.iterrows():
    cedente = row['CEDENTE']
    sacado = row['SACADO']
    nf = row['NF']
    valor = row['VALOR']
    ddd = row['DDD']
    tel = row['TELEFONE']
    InserirContatos('157',sacado,ddd,tel,cedente,nf,valor)
