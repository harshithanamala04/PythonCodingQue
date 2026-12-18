# Ask for three numbers and print the largest. Try solving it with if and elif rather than Python’s max().
first = int(input("Enter 1st number:"))
second = int(input("Enter 2nd number:"))
third = int(input("Enter 3rd number:"))

if first <= third and second <= third:
    print(f"Highest number is:{third}")
elif first >= second and first >= third:
    print(f"Highest number is:{first}")
else:
    print(f"Highest number is:{second}")



# f = int(input("ENter 1st:"))
# s = int(input("ENter 2nd:"))
# t = int(input("ENter 3rd:"))

# if f > s and f > t:
#     print(f"1st no {f} is the largest one")
    
# elif s > f and s > t:
#     print(f"2nd no {s} is the largest one")
    
# else:
#     print(f"3rd no {t} is the largest one")