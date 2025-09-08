
calificaciones = []

for i in range(5):
    calificacion = int(input(f"Captura calificación {i+1}: "))
    calificaciones.append(calificacion)

print("Las calificaciones capturadas son:")
for i, c in enumerate(calificaciones, start=1):
    print(f"Calificación {i}: {c}")
