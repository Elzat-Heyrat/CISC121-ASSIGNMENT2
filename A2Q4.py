def solution(A):
        seen = set()
        for num in A:
            seen.add(abs(num)) #store the absolute values in the list
        return  len(seen)