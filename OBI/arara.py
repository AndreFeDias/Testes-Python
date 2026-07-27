n, m = map(int, input().split())
ge = m - n

if ge % 2 == 0 or ge == 0:
    print("s")
else:
    print("n")
# esse daqui é so ver se a diferença entre os dois numeros é par ou impar indicando o espaçamento