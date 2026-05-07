salario=float(input("ingrese su salario:"))
if salario<=9582.47:
    iva=(salario)*.16
    print("su inpuesto a pagar es de:",iva) 
elif salario<= 100000:
     iva=(salario)*.20
     print("su inpuesto a pagar es de:",iva)
elif salario<= 200000:
        iva=(salario)*.20
        print("su inpuesto a pagar es de:",iva)
elif salario<=400000:
            iva=(salario)*.29
            print("su inpuesto a pagar es de:",iva)
elif salario>=400000:
      iva=(salario)*.29
      print("su inpuesto a pagar es de:",iva)
else:
       print("libre de inpuesto",salario)