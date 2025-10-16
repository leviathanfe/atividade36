# Sistema de Avaliação de Software
# Peça três notas (usabilidade, desempenho e segurança).
# O sistema será Aprovado se todas as notas forem ≥ 7.
# Se pelo menos uma for menor que 5, exiba “Reprovado”.
# Caso contrário, exiba “Necessita melhorias”.

print("▶ Insira 3 Notas ◀")

usabilidade = float(input("Nota de Usabilidade (0 a 10): "))
desempenho = float(input("Nota de Desempenho (0 a 10): "))
seguranca = float(input("Nota de Segurança (0 a 10): "))

if usabilidade >= 7 and desempenho >= 7 and seguranca >= 7:
    print("Aprovado")
elif usabilidade < 5 or desempenho < 5 or seguranca < 5:
    print("Reprovado")
else:
    print("Necessita melhorias")

