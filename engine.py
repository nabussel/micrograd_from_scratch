import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 3*x**2 - 4*x +5

a= 2
b = -3
c = 10
d = a*b + c

h = 0.0001
d1 = a*b+c
b = b+h
d2 = a*b+c
print('d1', d1)
print('d2',d2)
print('slope', (d2-d1)/h)

class Value:
    def __init__(self, data, _children = (), _op = '', label = ''):
        self.data = data
        self.grad = 0.0
        self._prev = set(_children)
        self._op = _op
        self.label = label
    
    def __repr__(self):
        return f"Value(data ={self.data})"
    
    def __add__(self, other):
        return Value(self.data + other.data, (self, other), '+')

    def __mul__(self, other):
        return Value(self.data * other.data, (self, other),'*')
a = Value(2.0, label = 'a')
b = Value(-3.0, label = 'b')
c = Value(10, label = 'c')
e = a*b; e.label = 'e'
d = e+c; d.label = 'd'
f = Value(-2, label = 'f')
L = d * f; L.label = 'l'
print(L)

def lol():
    a = Value(2.0, label = 'a')
    b = Value(-3.0, label = 'b')
    c = Value(10, label = 'c')
    e = a*b; e.label = 'e'
    d = e+c; d.label = 'd'
    f = Value(-2, label = 'f')
    L = d * f; L.label = 'l'


