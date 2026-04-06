Portal_Do_Aluno = {"Gabriel" : [8.0, 7.5, 9.0, 100],
                   "Pedro" : [5.0, 3.0, 3.0, 75],
                   "Luana" : [6.0, 7.0, 8.0, 50], 
                   "Katia" : [5.0, 3.0, 3.0, 80]}

Checar_aluno = input("escreva o nome do aluno desejado:").strip()

if Checar_aluno in Portal_Do_Aluno:
    notas = Portal_Do_Aluno[Checar_aluno]
    nota1 =notas[0]
    nota2= notas[1]
    nota3= notas[2]
    frequencia = notas[3]
    media = (nota1 + nota2 + nota3)/3 

    if frequencia >= 75 and media >= 7:
        print(f"Parabéns, o {Checar_aluno} foi aprovado com uma frequência de {frequencia} e média de {media:.2F}")
    elif media >= 7:
        print(f"O aluno: {Checar_aluno} foi reprovado pois ultrapassou o limite de faltas. sua % de presença foi: {frequencia}")
    elif frequencia >=75:
        print(f"O aluno: {Checar_aluno} foi reprovado pois não atingiu a média. média final = {media:.2F}")
    else:
        print(None)
else:
    print(f"O aluno {Checar_aluno} não foi encontrado")