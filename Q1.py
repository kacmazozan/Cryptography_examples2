import random
import requests
import math
import random
import warnings
import sympy

API_URL = 'http://harpoon1.sabanciuniv.edu:9999/'

# Change your id here
my_id = 32123  

def getQ1():
  endpoint = '{}/{}/{}'.format(API_URL, "Q1", my_id )
  response = requests.get(endpoint) 	
  if response.ok:	
    res = response.json()
    print(res)
    n, t = res['n'], res['t']
    return n,t
  else: print(response.json())

def checkQ1a(order):   #check your answer for Question 1 part a
  endpoint = '{}/{}/{}/{}'.format(API_URL, "checkQ1a", my_id, order)
  response = requests.put(endpoint) 	
  print(response.json())

def checkQ1b(g):  #check your answer for Question 1 part b
  endpoint = '{}/{}/{}/{}'.format(API_URL, "checkQ1b", my_id, g )	#gH is generator of your subgroup
  response = requests.put(endpoint) 	#check result
  print(response.json())

def checkQ1c(gH):  #check your answer for Question 1 part c
  endpoint = '{}/{}/{}/{}'.format(API_URL, "checkQ1c", my_id, gH )	#gH is generator of your subgroup
  response = requests.put(endpoint) 	#check result
  print(response.json())

def phi(n):
    amount = 0
    for k in range(1, n + 1):
        if math.gcd(n, k) == 1:
            amount += 1
    return amount

#n,t = getQ1()                # n :  727 , t : 121

#I want to check if 727 is prime so I am going to use totient function to see whether phi(727) is equal to 726.
#

n = 727
t = 121

if phi(n) == 726:
   print(f"{n} is a prime")
else:
    print(f"{n} is not a prime !")

#so 727 is prime. It can be said that order of the group Z*27 is 726 because
order= 726
checkQ1a(order)

#Q1 B
#So I need to find a primitive root of a Z*27 . Lets say G is a primitive root of Z*27 . We know that if and only if G^n = 1 (mod 727) then n = 0 mod (726). 
#Therefore n must be a multiple of 726.
# 
# 
# s
# 
# 
# 
# 
phi_of_726 = phi(726)
print(f"There are {phi_of_726} primitive roots of {n}") 

#We will try a power test for finding a primitive root. We will start from 2 and try until 725.
primitive_root =[]
for i in range(2,n):
    isPrimitiveRoot : bool = True
    for p in range (1,order):
       if ((i**p) % 727) == 1:
          isPrimitiveRoot = False
          break
    if isPrimitiveRoot:
       primitive_root.append(i)
       print(f"Found a primitive root and it is {i}")
       break
    
checkQ1b(primitive_root[0])    



#Q1 C  
# order of a subgroup = 121, order of Z*727 is 726
# 
# 
# 
# 
# 
# 
# 
# 
pr_of_subgr= -1
for i in range(2,726):
    isPrimitiveRoot : bool = True
    for p in range (1,t):
       if ((i**p) % 727) == 1:
          isPrimitiveRoot = False
          break
    if isPrimitiveRoot:
       pr_of_subgr = i
       print(f"Found a primitive root of a subgroup whose order is {t} and the root is {i}")
       break

checkQ1c(pr_of_subgr)


