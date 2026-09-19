#!/usr/bin/env python
# coding: utf-8

# In[128]:


import math

triple = [3,4,5] # corresponds to side lengths a,b,c
a = triple[0] # a is 3
b = triple[1] # b is 4
b = triple[2] # c is 5

def sideLengthToHyp(a,b):
    c = math.sqrt(a**2 + b**2)
    return c

def generateTriples(N):
    triples = []
    for a in range(1, N+1):
        for b in range(1, N+1):
            c = math.sqrt(a**2 + b**2) #used another variation to try it out
            if c % 1 == 0:
                triples.append([a,b, int(c)])
    return triples

def maxTriple(triples):
    max_triple = triples[0]
    for triple in triples:
        if triple[2] > max_triple[2]:
            max_triple = triple
    return max_triple

print("The value of the hypotenuse is: ", c)
print(generateTriples(5))
print(maxTriple(generateTriples(5))) # expected output: [3, 4, 5] or [4, 3, 5]
print(maxTriple(generateTriples(10))) # expected output: [6, 8, 10] or [8, 6, 10]
print(maxTriple(generateTriples(1000))) # expected output: [940, 987, 1363]

