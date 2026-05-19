import math
x = [1, 2, 3, 4, 5]
yb = [5, 21, 46, 81, 126]
ym = [7, 18, 30, 43, 57]

smte_buble = 0.0
smtd_buble = 0.0
smte_merge = 0.0
smtd_merge = 0.0

# g(x) = aX; X = x²

# somatorio i = 1 -> m g1(xi)g1(xi) * [a] = somatorio i = 1 -> m g1(xi)f(xi)
# para o caso do buble sort g1(xi) = x², logo g1(xi)² = x^4

for i in range(5):
    smte_buble += x[i]**4
    smtd_buble += x[i]**2 * yb[i]
a = smtd_buble / smte_buble

print(f"constante alpha: {a:.8f}")

# g(x) = bX; X = xlog2(x)

# somatorio i = 1 -> m g1(xi)g1(xi) * [a] = somatorio i = 1 -> m g1(xi)f(xi)
# para o caso do merge sort g1(xi) = xlog2(x)

for i in range(5):
    smte_merge += (x[i] * math.log2(x[i])) ** 2
    smtd_merge += (x[i] * math.log2(x[i])) * ym[i]
b = 0.0
b = smtd_merge/smte_merge

print(f"constante beta: {b:.8f}")

est_buble = a * (100**2)
print(f"a estimativa do buble para uma carga de 100 é: {est_buble:.8f}")

est_merge = b * (100*math.log2(100))
print(f"a estimativa do merge para uma carga de 100 é: {est_merge:.8f}")
