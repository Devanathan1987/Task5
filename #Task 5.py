#Task 5
# Given a list of dictionaries each representing a person with "name" and "age" keys, use lambda functions to filter out people under 18 and then map the remaining people name to a new list.

#my dictionary
people = [
    {"name": "Devanathan", "age":37},
    {"name": "Nithya","age":35},
    {"name": "Kethav", "age":10},
    {"name": "Yashvini","age":2}
]

adults = list(filter(lambda person: person["age"]>=18,people)) #filter the people who has age greater than or equal to 18
adult_name = list(map(lambda person: person["name"],adults)) #using the map function, adults are added in to the list
print(adult_name) # printing adult names



# Given a list of numbers, use the reduce function and a lambda expression to calculate the product of all the numbers in the list.

from functools import reduce # to use reduce function importing from functools
my_list = [10,7,3,5,4] #mylist has been created
product = reduce(lambda num1,num2: num1*num2,my_list,1) #using reduce method and lambda multiply all the numbers in the list
print (product) # output



# Write a list comprehension that creates a new list of squares of even numbers from a given list, using the lambda function to check for even numbers

my_numbers= [9,8,7,6,5,4,2] # created a list as mynumbers
even = lambda num1: num1 % 2 == 0 #identify the numbers are even if the decimals are zero
squares = [num1**2 for num1 in my_numbers if even(num1)] # multiply by the same number to get the squares
print(squares) #output

# write a lambda function to check if a given string is a number

my_string = "hello" # String1
my_string1 = "1234" # String2
is_num = lambda a: a.isnumeric() # using lambda, identify whether its number
print(is_num(my_string)) # output of 1st String
print(is_num(my_string1)) #output of 2nd string

# use a lambda function to extract the year, month and day from a datetime object
from datetime import datetime #import datetime
date = datetime(2026,3,10) #input today's date using the format as Year, month & date as sample
print((lambda x:(x.year,x.month,x.day))(date)) # print the output


# create a lambda function to generate a Fibonacci series up to n terms.

#Fibonacci series is a sequence of numbers where each number is the sum of the two preceding ones

num1= 8 # defining the number of items
fibonacci = lambda x: x if x<=1 else fibonacci(x-1)+fibonacci(x-2) # using the lambda function, using a logic to keep the output as Fibonacci series
for i in range(num1): # using for loop for 8 iterators
        print(fibonacci(i)) #print the output

