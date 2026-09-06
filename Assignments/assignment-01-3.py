#!/usr/bin/env python
# coding: utf-8

# In[17]:


def mulsum(A,B):
    total = 0
    for i in range(B):
        total += A
    return total


print(mulsum(0,5)) #expected output: 0
print(mulsum(5,0)) #expected output: 0
print(mulsum(1,1)) #expected output: 1
print(mulsum(4,1)) #expected output: 4
print(mulsum(1,4)) #expected output: 4
print(mulsum(5,10)) #expected output: 50
print(mulsum(10,5)) #expected output: 50


# In[ ]:





# In[ ]:




