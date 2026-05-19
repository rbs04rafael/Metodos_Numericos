import math

tempo = [0, 5, 10, 15, 20]
teta = [120, 95, 75, 60, 48]

#ln(teta) = -kt + ln(teta0), onde a = k, x = t, b = ln(teta0)
#g1(xi) = t e g2(xi) = 1

#construção das matrizes de somatório
linhas_d = 2
colunas_d = 2
linhas_e = 2
colunas_e = 1

matriz_e = [[0 for _ in range(colunas_d)] for _ in range(linhas_d)]
matriz_d = [[0 for _ in range(colunas_e)] for _ in range(linhas_e)]

#cálculo dos elementos das matrizes de somatório
for i in range(5):
    matriz_e[0][0] += tempo[i]**2
    matriz_e[0][1] += tempo[i]*1
    matriz_e[1][0] += 1*tempo[i]
    matriz_e[1][1] += 1

    matriz_d[0][0] += tempo[i] * math.log(teta[i])
    matriz_d[1][0] += 1 * math.log(teta[i])

a = 0
b = 3
erro = 1    

#gauss seidel
while(erro > 0.0000001):
    a_ant = a
    b_ant = b
    
    a = (matriz_d[0][0] - matriz_e[0][1] * b)/matriz_e[0][0]
    b = (matriz_d[1][0] - matriz_e[1][0] * a)/matriz_e[1][1]
    erro = max((a - a_ant)/a, (b - b_ant)/b)

theta_0 = math.exp(b)
print(f"o valor de k é: {-a:.4f}")
print(f"o valor de theta_0 é: {theta_0:.4f}")
print(f"a função aproximada é g(x) = {theta_0:.4f} * e^(-{-a:.4} * t)")

y = theta_0 * math.exp(a * 17)
print(f"o valor aproximado da temperatura para 17 min é: {y:.4f}")