frutas = ["maça","banana","laranja"]
for fruta in frutas:
    print(fruta)

for i in range(1, 6):
    print(i)

numeros = [1,2,3,4,5,6,7]
for n in numeros:
    if n % 2 == 0:
        print(f"o número, {n} é par")

import time
for i in range(10):
    print(i)
    time.sleep(1)
else:
    print("loop finalizado")
