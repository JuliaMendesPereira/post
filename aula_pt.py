import requests

post = "http://172.25.253.124:5000/put_alunos"

meus_dados = {

    'nome':'julia',
    'email': 'juju@gmail.com'
}

id = 4


response = requests.put(f"{post}/{id}",json=meus_dados)
print(response.status_code)