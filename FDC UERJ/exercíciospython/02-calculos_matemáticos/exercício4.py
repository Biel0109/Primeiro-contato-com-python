usuarios = {"admin" : '1234',
            "Thiago" : 'bumbumguloso',
            "Gabriel" : 'amoaana123',
            "Arrascaeta" :'amoonascimento'}

login = input('digite o seu usuário aqui:').strip()

if login in usuarios:
    senha = usuarios[login]
    senha_digitada = input('digite a sua senha').strip()
    if senha_digitada == senha:
        print('acesso perimitido') 
    else:
        print('senha incorreta')
else:
    print('usuário não existe')
              

            