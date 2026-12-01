def solution(A):  #store each distinct values in a set
    seen = set()
    for number in A:  #adding a duplicate does not change the set
        seen.add(number)
    return len(seen)