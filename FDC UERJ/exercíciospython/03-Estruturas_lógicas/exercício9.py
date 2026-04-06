Portal_Do_Aluno =  {"Sergio": [8.0, 7.5, 9.0], "Joao": [4.0, 5.0, 3.0], "Maria": [6.0, 5.5, 4.0]}

alunos = input('digite aqui o nome do aluno a ser avaliado.') .strip()
if alunos in Portal_Do_Aluno:
    notas = Portal_Do_Aluno[alunos]
    nota_1 = notas[0]
    nota_2 = notas[1]
    nota_3 = notas[2]
    media = (nota_1 + nota_2 + nota_3)/3 
    if media >= 7:
        print(f"Parabéns {alunos} você foi aprovado e sua média é {media:.2f}")
    elif media >=4:
        print(f"O {alunos} está de prova final. a média foi {media:.2f}")
    elif media <4:
        print (f"o {alunos} foi reprovado direto com nota {media:.2f}")
    else:
        print("nota não existe")
else:
    print('O alunos não existe')
