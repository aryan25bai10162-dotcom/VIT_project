# EMI Calculator program in Python

def emi_calculator(p, r, t):
    r=r/(12*100) # one month interest
    t=t*12
    emi=(p*r*pow(1+r,t))/(pow(1+r,t)-1)
    return emi

# driver code
principal = int(input("enter your principle amount"))
rate = int(input("enter your Rate of interest"))
time = int(input("enter your time"))
emi = emi_calculator(principal, rate, time)
print("Monthly EMI is= ", emi)

# This code is contributed by "Aryan Srivastava 25BAI10162"
