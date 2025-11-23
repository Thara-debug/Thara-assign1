'''Output the dictionary which contains only the odd numbers that are present in the input
list as keys and their cubes as values using list comprehension.'''

numbers=[int(x) for x in input("enter numbers giving space without giving enter:").split()]
result={n:n**7 for n in numbers if n % 2 != 0}
print(result)