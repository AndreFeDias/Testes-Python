N = int(input())
P = int(input())
dias = -1
bacteria = 1

while True:
    if bacteria >= N:
        print(dias)
        break
    else:
        bacteria *= P
        dias += 1


    