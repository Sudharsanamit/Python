# ✅ Iterative Approach (Best for Beginners)
# python
# Copy
# Edit
def fibonacci(n):
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

fibonacci(10)
# 🔍 Output for fibonacci(10):
# Copy
# Edit
# 0 1 1 2 3 5 8 13 21 34
# 🔁 How it works (step-by-step):
# Start with a=0, b=1
#
# Loop 10 times:
#
# Print current a
#
# Update: a = b, b = a + b
#
# 🌀 Recursive Approach (Conceptual, but not memory-efficient)
# python
# Copy
# Edit



def fibonacci_recursive(n):
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)

for i in range(10):
    print(fibonacci_recursive(i), end=" ")