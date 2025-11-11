def manipular_string():
    entrada = input() 
       
    primeiro_caractere = entrada[0]
    ultimo_caractere = entrada[-1]
    tres_primeiros = entrada[:3]
    tres_ultimos = entrada[-3:]

    vogais = "aeiouAEIOU"
    remover_vogais = "".join(letra for letra in entrada if letra not in vogais)

    print(primeiro_caractere)
    print(ultimo_caractere)
    print(tres_primeiros)
    print(tres_ultimos)
    print(entrada[::-1])
    print(entrada)
    print(remover_vogais)

manipular_string()

