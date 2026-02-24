 #Paso 1 :Solicita al usuario que ingrese el radio del circulo
import math


radio_del_circulo = float(input("Por favor , ingrese el radio del circulo:"))

   

   #Paso 2 : Calcular el area del circulo utilizando la formula  area= π*radio^2

area_del_circulo = math.pi * (radio_del_circulo**2)


   #Paso 3: Mostrar el usuario el area calculada
print("El area del circulo con radio , radio, ""es:", radio_del_circulo,"es:",area_del_circulo)
