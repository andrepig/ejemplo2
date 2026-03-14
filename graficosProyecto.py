import matplotlib.pyplot as plt
import pandas as pd

DatosSalud_Mental_Adolescentes = pd.read_excel("DatosSalud_Mental_Adolescentes.xlsx")
Estado_Emocional_Principal = ["Ansiedad","Tranquilo","Tristeza","Stress","Feliz"]
Edad = [14,16,15,17,13]

print(DatosSalud_Mental_Adolescentes.keys())
#estadisticas descriptivas
promedio = DatosSalud_Mental_Adolescentes["Nivel_Ansiedad (1-10)"].mean()
print(promedio)
print("estadisticas descriptivas generales")
print(DatosSalud_Mental_Adolescentes)

x = DatosSalud_Mental_Adolescentes ["Edad"]
y = DatosSalud_Mental_Adolescentes ["Nivel_Ansiedad (1-10)"]

plt.bar(x,y)
plt.xlabel("Edad")
plt.ylabel("Nivel de Ansiedad")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.plot(x,y)
plt.xlabel("Edad")
plt.ylabel("Nivel de Ansiedad")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.scatter(x,y)
plt.xlabel("Edad")
plt.ylabel("Nivel de Ansiedad")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

promedio = DatosSalud_Mental_Adolescentes["Nivel_Estrés (1-10)"].mean()
print(promedio)
print("estadisticas descriptivas generales")
print(DatosSalud_Mental_Adolescentes)

x = DatosSalud_Mental_Adolescentes ["Edad"]
y = DatosSalud_Mental_Adolescentes ["Nivel_Estrés (1-10)"]

plt.bar(x,y)
plt.xlabel("Edad")
plt.ylabel("Nivel Estrés")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.plot(x,y)
plt.xlabel("Edad")
plt.ylabel("Nivel Estrés")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.scatter(x,y)
plt.xlabel("Edad")
plt.ylabel("Nivel Estrés")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

promedio = DatosSalud_Mental_Adolescentes["Nivel_Tristeza (1-10)"].mean()
print(promedio)
print("estadisticas descriptivas generales")
print(DatosSalud_Mental_Adolescentes)

x = DatosSalud_Mental_Adolescentes ["Edad"]
y = DatosSalud_Mental_Adolescentes ["Nivel_Tristeza (1-10)"]

plt.bar(x,y)
plt.xlabel("Edad")
plt.ylabel("Nivel de tristeza")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.plot(x,y)
plt.xlabel("Edad")
plt.ylabel("Nivel de tristeza")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.scatter(x,y)
plt.xlabel("Edad")
plt.ylabel("Nivel de tristeza")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

promedio = DatosSalud_Mental_Adolescentes["Horas_Sueño"].mean()
print(promedio)
print("estadisticas descriptivas generales")
print(DatosSalud_Mental_Adolescentes)

x = DatosSalud_Mental_Adolescentes ["Edad"]
y = DatosSalud_Mental_Adolescentes ["Horas_Sueño"]

plt.bar(x,y)
plt.xlabel("Edad")
plt.ylabel("Horas_Sueño")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.plot(x,y)
plt.xlabel("Edad")
plt.ylabel("Horas de sueño")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.scatter(x,y)
plt.xlabel("Edad")
plt.ylabel("Horas de sueño")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

promedio = DatosSalud_Mental_Adolescentes["Calidad_Sueño (1-5)"].mean()
print(promedio)
print("estadisticas descriptivas generales")
print(DatosSalud_Mental_Adolescentes)

x = DatosSalud_Mental_Adolescentes ["Edad"]
y = DatosSalud_Mental_Adolescentes ["Calidad_Sueño (1-5)"]

plt.bar(x,y)
plt.xlabel("Edad")
plt.ylabel("Calidad_Sueño (1-5)")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.plot(x,y)
plt.xlabel("Edad")
plt.ylabel("calidad de sueño")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 

plt.scatter(x,y)
plt.xlabel("Edad")
plt.ylabel("Calidad de sueño")
plt.title("Datos de Salud Mental Adolescentes")
plt.show() 