# 1. Definição de entradas 1 = Ativo ou Favorável, 0 = Inativo ou Desfavorável
energia_renovavel = int(input("Energia Renovável (1/0): "))
bateria_critica = int(input("Bateria Crítica (1/0): "))
tarifa_reduzida = int(input("Tarifa Reduzida (1/0): "))
sistema_ok = int(input("Sistema OK (1/0): "))

# 2. Condicionais lógicas
# Carga Rápida: Exige sistema OK e ativa por urgência ou oportunidade de tarifa e energia limpa.
carga_rapida = (sistema_ok == 1) and ((bateria_critica == 1) or ((energia_renovavel == 1) and (tarifa_reduzida == 1)))

# Carga Eco: Exige sistema OK, energia renovável e atua com intertravamento (Carga Rápida inativa).
carga_eco = (sistema_ok == 1) and (energia_renovavel == 1) and (not carga_rapida)

# 3. Impressão dos resultados
print("\n--- Resultado da Lógica ---")
if carga_rapida:
    print("Modo de operação: Carga Rápida Ativada.")
elif carga_eco:
    print("Modo de operação: Carga Eco Ativada.")
else:
    print("Modo de operação: Sistema Desativado.")