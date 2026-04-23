
notas={
    "Ana":8,
    "Marcos":6,
    "Maria":10
}

media=sum(notas.values())/len(notas)

maior=max(notas.values())
menor=min(notas.values())

print("Maior Nota: {} e Menor Nota: {}".format(maior,menor))
print("Media de notas: ", media)