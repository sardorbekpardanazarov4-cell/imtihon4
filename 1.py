def reverse_integers(x):
    
    s = str(x)

    s = s.replace("-", "")

    
    s = s.replace("0", "")

    
    s = s[::-1]

    
    return int(s)

print(reverse_integers(-1050))  
print(reverse_integers(120))    
print(reverse_integers(-123))   
print(reverse_integers(123))    
