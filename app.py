import time

print("\nA iniciar o sistema...")
time.sleep(5)
print("\nA procurar...")
time.sleep(5)
print("\nPessoa encontrada: Édi de Ari Alves Figueiras")
time.sleep(2)
print("\nO sistema exige uma confirmação de identidade.\n")
time.sleep(2)
while True:
    juro = input("Completa: Juro ").strip().lower()
    if juro == "joca":
        time.sleep(1)
        print("\nA analisar relacionamento...")
        break
    else:
        print("Tenta outra vez\n")
time.sleep(2)

print("\nEstado atual: Existem assuntos por resolver.")
time.sleep(2)

print("\nA iniciar protocolo de renovação...")
time.sleep(2)

print("\nAVISO: Foi detetado um sentimento impossível de apagar.")
time.sleep(3)

print("\nPor isso, meu amor...")
time.sleep(2)

print("\nDesta vez, o QR Code é meu.")
time.sleep(2)

print("\nE o pedido também.")
time.sleep(3)
while True:
    pedido = input("\nQueres namorar comigo?\n").strip().lower()
    if pedido == "sim":
        print("\nA tua bebé é a mulher mais feliz do mundo!\n")
        break
    elif pedido == "não":
        print("O meu coração ficará à tua espera.️..")
    else:
        print(f"Resposta inválida")
