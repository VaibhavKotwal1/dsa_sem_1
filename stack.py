# for i in range(len(res)):[cite: 1]
#     print(f" {i} -> {res[i]}")[cite: 1]

def anagram(n1, n2):[cite: 1]
    freq = [0] * 10[cite: 1]
    
    while(n1 != 0):[cite: 1]
        last_digit = n1 % 10[cite: 1]
        freq[last_digit] += 1[cite: 1]
        n1 //= 10[cite: 1]
        
    while(n2 != 0):[cite: 1]
        last_digit = n2 % 10[cite: 1]
        freq[last_digit] -= 1[cite: 1]
        n2 //= 10[cite: 1]
        
    for i in freq:[cite: 1]
        if(i != 0):[cite: 1]
            return False[cite: 1]
            
    return True[cite: 1]

n1 = 1221[cite: 1]
n2 = 1212[cite: 1]

res = anagram(n1, n2)[cite: 1]

print(f"{n1} and {n2} are anagram: {res}")[cite: 1]