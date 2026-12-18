estudiantes = [{"nombre": "Ana", "nota": 4}, {"nombre": "Luis", "nota": 3}, {"nombre": "Marta", "nota": 5}]
for est in estudiantes: 
    print (est["nombre"], "tiene", est["nota"])
    
def factorial(n): 
    if n == 0: 
        return 1
    return n * factorial(n-1)
print(factorial(5))