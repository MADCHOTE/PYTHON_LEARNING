def number_pattern(n):
    random=''
    if isinstance(n,int):
        if n>=1:
            for i in range(1,n+1):
                random+=str(i)+' '
            return random.strip()
        else:
            return "Argument must be an integer greater than 0."
    else:
        return "Argument must be an integer value."
print(number_pattern(12))