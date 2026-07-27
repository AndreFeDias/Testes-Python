# le ints
t1, t2, t3, t4 = map(int, input().split())

# calc max dispositivos
max_devices = (t1 + t2 + t3 + t4) - 3

print(max_devices)