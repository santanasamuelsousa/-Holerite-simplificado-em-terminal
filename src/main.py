print("""
=============================================================================

                        CALCULADORA DE PROVENTOS

=============================================================================
    Seja bem vindo a calculadora de proventos! Essa calculadora tem o intuito
    de evitar surpresas na hora do recebimento do salario da nossa empresa
    Roadmap Dados LTDA.
    Nas proximas intruções serão necessarios a informação de alguns dados.

""")



name = str(input("Digite seu nome: "))
print(f"Seja muito bem vindo {name}! vamos pedir algumas informações a seguir:")


     
slBruto = float(input("Digite o valor do seu salario bruto:"))
hrsExtra = float(input("Digite em horas, quantas horas foram feitas esse mês"))

if  slBruto <=0 or hrsExtra <0:
    print("Você digiitou um valor não valido")
    exit()

    try:
        dependentes = int(input("""
    Você possuem dependentes?
    Digite o numero correspondente
    1 - Sim 
    2 - Não
    """))


    except ValueError:

        print("Você não informou um valor valido.")

    else:
        if dependentes == 1:
            dependentes_number = int(input("Digite o numero de depentes:"))
            slDesconto_dependente = 00
            slDesconto_dependente = (dependentes_number*50)

        elif dependentes == 2:
            slDesconto_dependente = 0
            print("OK, você não tem desconto de dependentes")     
            
        else:
            print("Você não informou dados corretamente")


        if slBruto > 4000:
                desconto =   (slBruto*0.12) 
                slDeconto = slBruto - desconto
        elif slBruto > 2000 :
                desconto = (slBruto*0.10)
                slDeconto = slBruto - desconto 
        else:
                desconto = (slBruto*0.08)
                slDeconto = slBruto - desconto


valorHora = (slBruto/160)
horaExtra = (valorHora * hrsExtra) * 1.5
slLiquido = (horaExtra + slDeconto) - slDesconto_dependente

print(f"""
=============================================================================

                        CALCULADORA DE PROVENTOS

=============================================================================
||                                                                          ||
||                                                                          ||
||                                                                          ||
||    Seu salario liquido é de:{slLiquido:.2f}                              ||
||    Seus  descontos são de:{desconto:.2f}, {slDesconto_dependente:.2f}    ||
||    Seus acrescimos de hora extra são de:{horaExtra:.2f}                  ||
||                                                                          ||
||                                                                          ||
||                                                                          ||
=============================================================================
||                                                                          ||
||                                                                          ||
=============================================================================
""")


