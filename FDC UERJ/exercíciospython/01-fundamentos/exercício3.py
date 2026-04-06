Notas_finais = {"Rodrigo" : 9.0 ,    
                "Larissa" : 6.0 , 
                "Gabriel" : 10 , 
                "Pedro" : 3.0 , 
                "Rafaela" : 7.0} 

situação_final = input('escreva o nome do aluno desejado:') .strip()

if situação_final in Notas_finais:
    notas = Notas_finais[situação_final]
    print(f"a nota do {situação_final} é {notas}") 
    if notas >= 7.0:
        print('o aluno foi aprovado')
    else:
        print('o aluno está de prova final')
else:
    print(f"o {situação_final} não foi encontrado")




    

    
