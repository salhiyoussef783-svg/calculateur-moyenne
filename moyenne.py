total = 0
total_coef = 0

n = int(input("Nombre de matières : "))
while n <= 0:
    n = int(input("Nombre de matières (au moins 1) : "))

for i in range(n):
    print("Matière", i + 1)
    note = float(input("Note sur 20 : "))
    while note < 0 or note > 20:
        note = float(input("Note entre 0 et 20 : "))
    coef = float(input("Coefficient : "))
    while coef <= 0:
        coef = float(input("Coefficient positif : "))
    total = total + note * coef
    total_coef = total_coef + coef

moyenne = total / total_coef
print("Moyenne :", round(moyenne, 2))
