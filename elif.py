# nota = input("Digite a sua nota:") 

# if nota >= 8:
#     print("nota exelente")

# elif nota >6 and nota <= 7:
#     print("na media")
# elif nota <=5:
#     print("recuperaçao")
# else:
#     print("nenhuma das opcoes")

idade = int(input("Digite a sua idade:") )

if idade <= 12:
    print("Criança")
elif idade >13 and idade <= 17:
    print("Adolescente")
elif idade >18 and idade <= 59:
    print("Adulto")
elif idade >=60:
    print("Idoso")
else: 
    print("nenhuma das opcoes")


