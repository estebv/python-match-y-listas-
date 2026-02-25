from restar import restar
from operacion import multiplicar,dividir

def suma(g,h,e):
    return g+h+e
suma(1,2,3)

resultadosHistorico=[]

condicion = True
while (condicion):
    print("Bienvenido a la calculadora")
    print(" 1 suma")
    print(" 2 restar")
    print(" 3 multiplicar")
    print(" 4 dividir")
    print(" 5 salir")

    opcion=input("ingresa la opcion para la operacion")


    if(opcion!=5 or opcion!="5"):
        num1=int(input("digite un numero"))
        num2=int(input("digite un numero"))
    
    match opcion:
        case "1":
            print(f"el resultado es:{(num1 + num2)}")
            resultadosHistorico.append((num1+num2))
        case "2":
             print(f"el resultado es:{restar(num1,num2)}")
        case "3":
            multiplicar(num1,num2)
        case "4":
             print(f"el resultado es:{dividir(num1,num2)}")
        case "5":
             print("gracis por calcular con nosotros")
             condicion=False
        case _:
             print ("seleccione una opcion disponible")
    print (resultadosHistorico)

    
        
        
        





