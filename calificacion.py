nota1=float(input("ingresa la primer nota: "))
nota2=float(input("ingresa la segunda nota: "))
r=nota1+nota2
calificacion=r/2
if calificacion>=8:
        print("calificaion aprovatoria: ",calificacion)
else:
        print ("tines que presentar ordinario")
        ord = float(input("introduce la calificacion de ordinario"))
        r = (calificacion + ord)/2
        if r >=6:
            print("Aprovaste con: ",r)
        else:
                print ("reprobaste")
