import requests
import json



def GeraToken():
    url = "https://api.ph3a.com.br/DataBusca/api/Account/Login"
    headers = {"Content-Type": "application/json"}
    data = json.dumps({"UserName": "9c033d2b-66ee-a396-cd24-62fcf90e03dd"})

    response = requests.post(url, headers=headers, data=data)

    print(response.status_code)
    dados = response.json()
    token = dados['data']['Token']
    return token

def consultaDados(cnpj):
    url = "https://api.ph3a.com.br/DataBusca/data"
    headers = {"Content-Type": "application/json", "Token": GeraToken()}
    data = json.dumps({"Document": cnpj})

    response = requests.post(url, headers=headers, data=data)
    dados = response.json()
    dados = dados.get('Data', {})
    telefones = [t.get('FormattedNumber') for t in dados.get('Phones', [])]
    emails = [e.get('Email') for e in dados.get('Emails', [])]

    enderecos = dados.get('Addresses', [])
    if enderecos:
        endereco = enderecos[0]
        cep = endereco.get('ZipCode')
        rua = endereco.get('Street')
        numero = endereco.get('Number')
        bairro = endereco.get('District')
        cidade = endereco.get('City')
        estado = endereco.get('State')
        logradouro = f'{rua}, {numero}' if rua and numero else None
    else:
        cep = rua = numero = bairro = cidade = estado = logradouro = None

    dados_validados = {
        'cep': cep,
        'logradouro': logradouro,
        'bairro': bairro,
        'cidade': cidade,
        'estado': estado,
        'email': emails,
        'telefone': telefones
    }
    return dados_validados




