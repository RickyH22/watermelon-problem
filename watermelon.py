# Watermelon Problem (Codeforces 4A)
# Solution by Ricky Hull

# Read the weight of the watermelon
w = int(input())

# Logic:
# To divide into two even parts, we need two even numbers that sum to w
# For example: w = 8 can be 2+6 or 4+4
# 
# Key insight: If w is even and greater than 2, we can always divide it
# - If w is odd, we can't make two even numbers sum to an odd number
# - If w is 2, we can only do 1+1, but 1 is odd (not allowed)
# - If w is even and w > 2, we can always do it (like 2 + (w-2))

if w > 2 and w % 2 == 0:
    print("YES")
else:
    print("NO")
