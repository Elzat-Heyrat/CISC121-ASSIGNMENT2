def solution(A):
    values = sorted(A)
    for i in range(len(values)-2):
        a = values[i]
        b = values[i+1]
        c = values[i+2]
        
        #check three inequalities
        if a + b > c and b + c > a and c + a > b:
            return 1
    return 0