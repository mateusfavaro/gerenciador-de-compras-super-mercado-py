print('Simulador de compras no mercado!!')
print(' ')
print('Em compras de 5 ou mais produtos, você receberá um desconto de 10% :)')
print(' ')

# Nome do produto comprado

produto = input('Digite o produto: ')
print()

# Preço unitário (aceita int ou float)

while True:
    preco_unitario = input("Digite o preço do produto: ").replace(',', '.')
    try:
        preco_unitario = float(preco_unitario)
        break
    except ValueError:
        print("Preço inválido. Digite um número válido (ex: 9.90).")
print()
# print (str(preco_unitario).replace('.', ','))

# Quantidade (apenas int)

while True:
    quantidade = input("Digite a quantidade do produto: ")
    if quantidade.isdigit():
        quantidade = int(quantidade)
        break
    else:
        print("Quantidade inválida. Digite um número inteiro, ex: 5.")
print()

# # # Cálculo do valor total e desconto


valor_total = preco_unitario * quantidade
valor_cdesconto = preco_unitario * quantidade

# # #Aplicando desconto de 10% se a quantidade for maior que 5

if quantidade > 5:
    valor_cdesconto = valor_cdesconto * 0.9

print()
print("Produto:", produto)
print()
print("Quantidade comprada:", quantidade)
print()
print(f'valor da compra sem desconto: R$ {valor_total:.2f}'.replace('.', ','))
print()
print(
    f'valor da compra com desconto: R$ {valor_cdesconto:.2f}'.replace('.', ','))
print()
print()
print()

#         o .replace nesse caso serve para substituir qualquer caractere por outro... Na linha em questão foi o . por ,   -- mas poderia ser literalmente qualquer caractere.
