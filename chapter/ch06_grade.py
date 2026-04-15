def grade(f):
    if f < 3 :
        return "you 1f"
    elif 2 < f < 5:
        return "you 2f"
    else :
        return "you 3f"
    
s = int(input("몇 학년인가효..? : "))
print(grade(s))