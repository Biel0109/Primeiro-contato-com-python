alunos = ["Rodrigo", "Beatriz", "Vinícius", "Larissa"]
notas = [9.5, 8.0, 7.5, 10.0]
Tabela = dict(zip(alunos, notas))

mostrar_notas = input('digite o nome do aluno desejado:')
print (f"buscando notas do aluno selecionado:{mostrar_notas} é {Tabela[mostrar_notas]}")

                                              