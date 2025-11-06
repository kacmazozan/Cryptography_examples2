import copy 
import random
def LFSR(C, S):
    L = len(S)
    fb = 0
    out = S[L-1]
    for i in range(0,L):
        fb = fb^(S[i]&C[i+1])
    for i in range(L-1,0,-1):
        S[i] = S[i-1]

    S[0] = fb
    return out

def FindPeriod(s):
    n = len(s)
    for T in range(1,n+1):
        chck = 0
        for i in range(0,n-T-1):
            if (s[i] != s[i+T]):
                chck += 1
                break
        if chck == 0:
            break
    if T > n/2:
        return n
    else:
        return T        

def PolPrune(P):
    n = len(P)
    i = n-1
    while (P[i] == 0):
        del P[i]
        i = i-1
    return i

def PolDeg(P):
    n = len(P)
    i = n-1
    while (P[i] == 0):
        i = i-1
    return i

# P gets Q
def PolCopy(Q, P):
    degP = len(P)
    degQ = len(Q)
    if degP >= degQ:
        for i in range(0,degQ):
            Q[i] = P[i]
        for i in range(degQ, degP):
            Q.append(P[i])
    else: # degP < deqQ
        for i in range(0,degP):
            Q[i] = P[i]
        for i in range(degP, degQ):
            Q[i] = 0
        PolPrune(Q)           

def BM(s):
    n = len(s)

    C = []
    B = []
    T = []
    L = 0
    m = -1
    i = 0
    C.append(1)
    B.append(1)

    while(i<n):
        delta = 0
        clen = len(C)
        for j in range(0, clen):
            delta ^= (C[j]*s[i-j])
        if delta == 1:
            dif = i-m
            PolCopy(T, C)
            nlen = len(B)+dif
            if(clen >= nlen):
                for j in range(dif,nlen):
                    C[j] = C[j] ^ B[j-dif]
            else: # increase the degree of C
                for j in range(clen, nlen):
                    C.append(0)
                for j in range(dif, nlen):
                    C[j] = C[j] ^ B[j-dif]
            PolPrune(C)
            if L <= i/2:
                L = i+1-L
                m = i
                PolCopy(B, T)  
        i = i+1    
    return L, C

'''
# Example usage
import random
length = 256
##########################
print ("LFSR: **************")
L = 7
C = [0]*(L+1)
S = [0]*L
    
C[0] = C[1] = C[7] = 1 # 1+x+x^7

for i in range(0,L):            # for random initial state
    S[i] = random.randint(0, 1)
print ("Initial state: ", S) 

keystream = [0]*length
for i in range(0,length):
     keystream[i] = LFSR(C, S)
    
print ("First period: ", FindPeriod(keystream))
print ("L and C(x): ", BM(keystream))
print ("keystream: ", keystream)
'''
#x1 = [1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0]
#print ("\nL and C(x): ", len(x1), BM(x1))
length = 2048
L1=8
C1= [0]*(L1+1)
S1=[0]*L1

C1[0]= C1[2] = C1[3] =C1[4] =C1[8] = 1

for i in range(0,L1):
    S1[i] = random.randint(0,1)
if all(bit == 0 for bit in S1):
    S1[0] = 1
key_stream1 = [0]*length
for i in range(0,length):
     key_stream1[i] = LFSR(C1, S1)
print ("First period: ", FindPeriod(key_stream1))
print ("L and C(x): ", BM(key_stream1))
print ("keystream: ", key_stream1)

length = 2048
L2=4
C2= [0]*(L2+1)
S2=[0]*L2

C2[0]= C2[2] = C2[4]  = 1

for i in range(0,L2):
    S2[i] = random.randint(0,1)
if all(bit == 0 for bit in S2):
    S2[0] = 1
key_stream2 = [0]*length
for i in range(0,length):
     key_stream2[i] = LFSR(C2, S2)
print ("First period: ", FindPeriod(key_stream2))
print ("L and C(x): ", BM(key_stream2))
print ("keystream: ", key_stream2)


length = 2048
L3=5
C3= [0]*(L3+1)
S3=[0]*L3

C3[0]= C3[2] = C3[5]= 1

for i in range(0,L3):
    S3[i] = random.randint(0,1)
if all(bit == 0 for bit in S3):
    S3[0] = 1
key_stream3 = [0]*length
for i in range(0,length):
     key_stream3[i] = LFSR(C3, S3)
print ("First period: ", FindPeriod(key_stream3))
print ("L and C(x): ", BM(key_stream3))
print ("keystream: ", key_stream3)

max_period_1 = 2**L1 - 1  # 255
actual_period_1 = FindPeriod(key_stream1)
print(f"\nLFSR 1 Analysis:")
print(f"Maximum possible period: {max_period_1}")
print(f"Actual period: {actual_period_1}")
if actual_period_1 == max_period_1:
    print("Answer: YES - p1(x) generates MAXIMUM period sequence")
else:
    print("Answer: NO - p1(x) does NOT generate maximum period sequence")

# After LFSR 2
max_period_2 = 2**L2 - 1  # 15
actual_period_2 = FindPeriod(key_stream2)
print(f"\nLFSR 2 Analysis:")
print(f"Maximum possible period: {max_period_2}")
print(f"Actual period: {actual_period_2}")
if actual_period_2 == max_period_2:
    print("Answer: YES - p2(x) generates MAXIMUM period sequence")
else:
    print("Answer: NO - p2(x) does NOT generate maximum period sequence")

# After LFSR 3
max_period_3 = 2**L3 - 1  # 31
actual_period_3 = FindPeriod(key_stream3)
print(f"\nLFSR 3 Analysis:")
print(f"Maximum possible period: {max_period_3}")
print(f"Actual period: {actual_period_3}")
if actual_period_3 == max_period_3:
    print("Answer: YES - p3(x) generates MAXIMUM period sequence")
else:
    print("Answer: NO - p3(x) does NOT generate maximum period sequence")