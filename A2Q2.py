def solution(A):
    values = sorted(A)
    result1 = values[-1] * values[-2] * values[-3] #multiple three largest numbers
    result2 = values[0] * values[1] * values[-1] #check the smallest numbers ,because two negatives make a positive
    return max(result1,result2) #compare the result