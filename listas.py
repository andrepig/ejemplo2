from ObjetoPersona import Persona

semana = ["domingo","lunes","martes","miercoles","jueves","viernes","sabado","domingo"]

print(semana[0])
print(semana[0:3])
semana.append("sabado")
print(semana)

#Ciclo for, me permite recorrer la lista elemento por elemento

for elemento in semana:
    print("hoy es dia:",elemento)

    calificaciones = [2.5,3,4.5,1,2.8]

print(len(calificaciones))    

promedio = 0

for nota in calificaciones:
    print(nota*0.2)
    promedio = promedio + (nota*0.2)

print("el promedio es:",promedio)

listaNumeros = [3,7,9,23,12,52] 

sumatoria=0
for numero in listaNumeros:
    sumatoria =sumatoria + numero

print(sumatoria)    

listaPersonas = []
persona1 = Persona(46377498,"Andrea",45)
persona2 = Persona(46369584,"Yolima",52)
listaPersonas.append(persona1.to_json())
listaPersonas.append(persona2.to_json())
print(listaPersonas)