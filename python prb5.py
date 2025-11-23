'''Design a module math_utils.py with functions:
factorial(n)
is_prime(n)
gcd(a,b)
include exception handling for invalid or negative inputs 
.Import and test these functions from another script.'''
def factorial(n):
    if not isinstance(n,int):
        raise TypeError("factorial() on;y accepts integers")
    if n<0:
        raise ValueError("factorial() not defined for negative numbers")
    if n==0 or n==1:
        return 1
    return n*factorial(n-1)

def is_prime(n):
    if not isinstance(n,int):
        raise TypeError("is_prime() only accepts integers")
    if n<0:
        raise ValueError("negative numbers cannot be prime")
    if n<2:
        return False
    
    for  i in range (2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True       

def gcd(a,b):
    if not(isinstance(a,int) and isinstance(b,int)):
        raise TypeError("gcd() only accepts integers")
    if a<0 or b<0:
        raise ValueError("gcd() inputs must be non-negative")
    while b!=0:
        a,b=b,a%b
    return a

print("factorial of 5:",factorial(5))
print("is 17 prime?:",is_prime(17))
print("gcd of 12 and 18:",gcd(12,18))