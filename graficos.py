import matplotlib.pyplot as plt
import pandas as pd

notasEstudiantes = pd.read_excel("notas_estudiantes.xlsx")
nombres = ["clara Ines","Yolima","Cristina","Julian","Andrea","Fredy","Jaime","Daniel"]
edad = [76,52,51,48,46,56,59,55]

#estadisticas descriptivas
promedio = notasEstudiantes["Matematicas"].mean()
print(promedio)
print("estadisticas descriptivas generales")
print(notasEstudiantes.describe())

x = notasEstudiantes["Nombre"]
y = notasEstudiantes["Matematicas"]
plt.bar(x,y)
plt.xlabel("Nombres")
plt.ylabel("Nota")
plt.title("notas de matematicas de estudiantes")
plt.show() 

plt.plot (nombres,edad)

plt.xlabel("Nombres")
plt.ylabel("Edad")
plt.title("edades de personas registradas")
plt.show()

plt.scatter (nombres,edad)

plt.xlabel("Nombres")
plt.ylabel("Edad")
plt.title("edades de personas registradas")
plt.show()