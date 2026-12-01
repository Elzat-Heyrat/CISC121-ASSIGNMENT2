def solution(K,M,A):
    low = max(A) #every block limit must allow the largest element
    high = sum(A) #one block can hold the entire array
    while low < high:
        limit = (low + high) // 2
        blocks = 1
        current_sum = 0
        
        for num in A:
            if current_sum + num > limit:
                blocks +=1               #out this number at the start of a new block
                current_sum = num
            else:
                current_sum += num
        if blocks <= K:
            high = limit     #this limit works and could be the answer
        else:
            low = limit + 1 #The limit must be larger
    return low