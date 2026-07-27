A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())

evens = 0
# conta quantos numeros sao pares
if A % 2 == 0:
    evens += 1
if B % 2 == 0:
    evens += 1
if C % 2 == 0:
    evens += 1
if D % 2 == 0:
    evens += 1
if E % 2 == 0:
    evens += 1

print(f"{evens} valores pares")