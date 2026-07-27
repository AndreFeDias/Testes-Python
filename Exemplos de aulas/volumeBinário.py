originalVolume = 100
inputVolume = int(input("Volume sonoro "))
inputVolumeBinary = bin(inputVolume)[2:].zfill(8)

print("Volume original binário", bin(originalVolume)[2:])
print("Volume sonoro em binário ", inputVolumeBinary)

print()
originalVolume = inputVolume

print("Novo volume ", originalVolume)