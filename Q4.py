import math
import random
import warnings
import sympy

def phi(n):
    amount = 0
    for k in range(1, n + 1):
        if math.gcd(n, k) == 1:
            amount += 1
    return amount

def gcd(a, b):
    """Calculate the Greatest Common Divisor of a and b.

    Unless b==0, the result will have the same sign as b (so that when
    b is divided by it, the result comes out positive).
    """
    while b:
        a, b = b, a%b
    return a

def egcd(a, b):
    x,y, u,v = 0,1, 1,0
    while a != 0:
        q, r = b//a, b%a
        m, n = x-u*q, y-v*q
        b,a, x,y, u,v = a,r, u,v, m,n
    gcd = b
    return gcd, x, y

def modinv(a, m):
    gcd, x, y = egcd(a, m)
    if gcd != 1:
        return None  # modular inverse does not exist
    else:
        return x % m
      
small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109,
                113]

def check_small_primes(p):
    for i in small_primes:
        if p%i==0:
            return -1
    return 1
    
def random_prime(lower_bound, upper_bound):
    warnings.simplefilter('ignore')
    chck = False
    while chck == False:
        p = random.randrange(lower_bound, upper_bound)
        if p < 10000:
            chck = sympy.isprime(p)    
        elif check_small_primes(p) == 1:
            chck = sympy.isprime(p)
    warnings.simplefilter('default')    
    return p




def find_solutions(a,b,n):
    #ax = b mod n first check if gcd =1
    number_of_solutions = 0
    one_sol = False
    many_sol = False
    solution_set=[]
    gcd_a_n = gcd(a,n)
    if gcd_a_n ==1:
        print("1 solution exist")
        one_sol = True
        many_sol =False
        
    else:
        if b % gcd_a_n ==0:
            print(f"{gcd_a_n} many solutions exist")
            one_sol = False
            many_sol =True
            number_of_solutions = gcd_a_n
        else: 
            one_sol =False
            many_sol= False
            print(f"0  solutions exist")

            
            

    #calculate mod inverse of a and then multiply it with b.
    # x = a^-1 b mod n
    if one_sol:
        a_inv = modinv(a,n)
        solution = (a_inv * b) % n
        solution_set.append(solution)
        return solution_set
    elif many_sol:
        a_reduced = a // gcd_a_n
        b_reduced = b // gcd_a_n
        n_reduced = n // gcd_a_n
        
        a_inv = modinv(a_reduced,n_reduced)
        solution = (a_inv * b_reduced) % n_reduced
        for i in range(number_of_solutions):
            solution_set.append(solution +(i*n_reduced))
        return solution_set    
    else:
        return []


b=105464026945070858355033892338746216755659800345294091434905045874185986304116
a=58313109095912660368089572854086661302198151630833737259767191895592592694809
n=88592662045661762400552281285050201015055302396031509521286476602328789670919
sol1 = find_solutions(a,b,n)
print("Sol1 is ",sol1)
print()
n=11692397172479446053080942208265486025867320037337004849340089677385578254068
a=6606068564755230947868145058522571902436268986065426793020043995031466893199
b=9480994875604227463510639518521239404651420097176208349425457267636856846912
sol2 = find_solutions(a,b,n)
print("Sol2 is ",sol2)
print()

n=1909795650703245620303014541557322280174055277584239932784378977215167575757
a=2007141848701210546988268492358197951184724263878663396649816711448481151986
b=30848184124676356164222598555413109716014323085681432055598803382264134819144
sol3 = find_solutions(a,b,n)
print("Sol3 is ",sol3)
print()

n=26027666951815260437734987605038907540455146403605726622104604763282688035988
a=92569161548511803142814620832282950955357352408072832830812870955099340035854
b=1781338050780269179912941936712243184138000411054761503108133949956468105236
sol4 = find_solutions(a,b,n)
print("Sol4 is ",sol4)
print()
