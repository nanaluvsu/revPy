import pandas as pd
import numpy as np

def ex1():
    ls = [];
    ev = [];
    im = [];
    for i in range(20):
        ls.append(input("Número: "))
    for j in ls:
        if int(j) % 2 == 0:
            ev.append(j)
        else:
            im.append(j)
    
    for i in ls:
        print(i)
    print(len(ls))

    print("Pares")
    for j in ev:
        print(j)
    print(len(ev))

    print("Ímpares")
    for k in im:
        print(k)
    print(len(im))

def ex2():
    ls = []

    for i in range(10):
        ls.append(int(i+1))

    for i in ls:
        print(i)
        if i <= 0:
            ls.pop(i)
    
    print("array dps")
    for j in ls:
        print(j)

if __name__ == "__main__":
    op = input("oii escolhe pfv")

    match int(op):
        case 1:
            ex1()
        case 2: 
            ex2()