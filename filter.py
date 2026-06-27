def odd(x):
    return x%2!=0
x=[1,2,3,4,5,6,7,8,9,10]
oddnumber=filter(odd,x)
print(list(oddnumber))