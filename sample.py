# def my_name(func):
#     def check():
#         print('What is your Name')
#         func()
#         print('Thank You')
#     return check
# @my_name
# def main():
#     print('Manoj Nayak')
# main()


# class person():
#     def __init__(self, fname, lname):
#           self.fname = fname
#           self.lname = lname
#     def name(self):
#         print(f'My name is {self.fname} {self.lname}')
# obj = person('Manoj','Nayak')
# obj.name()


# Combine both list and sort
# a = [7,1,3,5]
# b = [8,2,4,6]
# out = a+b
# for i in range(len(out)):
#     for j in range(len(out)-1):
#         if out[j] > out[j+1]:
#             out[j], out[j+1] = out[j+1], out[j]
# print(out)


# Factorial of a Num
# num = int(input("Please Enter The Number : "))
# if num == 0 or num == 1:
#     print('1')
# else:
#     factorial = 1
#     for i in range(1, num+1):
#         factorial *= i
#     print(f'Factorial of {num} is {factorial}')


# Prime Number of not
# num = int(input("Please Enter The Number : "))
# if num <= 1:
#     print(f'{num} is not a prime number')
# else:
#     is_prime = True
#     for i in range(2, num):
#         if num % i == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print(f'{num} is a prime number')
#     else:
#         print(f'{num} is not a prime number')


# Largest Element in a List 
# lst = [1,4,5,7,28,13,15,76]
# max = lst[0]
# for i in lst:
#     if i > max:
#         max = i 
# print(f'Largest Element is {max}')


# Second Largest Element in a List 
# def main(lst):
#     max1 = max2 = lst[0]
#     for i in lst:
#         if i > max1:
#             max2 = max1
#             max1 = i
#         else:
#             if i > max2 and i != max1:
#                 max2 = i
#     return max2
# lst = [1,4,5,7,28,13,15,76]
# print(main(lst))


# Remove Duplicates from a List and Sort
# lst = [1,3,5,3,2,5,7,5,4]
# out = []
# for i in lst:
#     if i not in out:
#         out.append(i)
# print(out)
# for i in range(len(out)):
#     for j in range(len(out)-1):
#         if out[j] > out[j+1]:
#             out[j], out[j+1] = out[j+1], out[j]
# print(out)


# Find the Missing Number in a List 
# lst = [1, 2, 3, 9, 5, 6, 8, 11]
# max_num = 0
# for i in lst:
#     if i > max_num:
#         max_num = i
# print(max_num)
# missing_num = []
# for i in range(1,max_num):
#     if i not in lst:
#         missing_num.append(i)
# print(missing_num)


# from flask import Flask
# app = Flask(__name__)
# @app.route('/')
# def name():
#      return "My name is Manoj Nayak"
# if __name__ == "__main__":
#      app.run()


# from fastapi import FastAPI
# import uvicorn
# app = FastAPI()
# @app.post('/name')
# def name(name:str):
#     return f"My name is {name}"
# if __name__ == "__main__":
#     uvicorn.run("sample:app")


# Count the string and swap it 
# Input =	"apple one two two apple apple i am using the apple Iphone"
# lst = Input.split()
# out = {}
# for key in lst:
#     if key not in out:
#         out[key] = 1
#     else:
#         out[key] +=1
# print(out)
# swapout = {}
# for key, val in out.items():
#     if val in swapout:
#         swapout[val].append(key)
#     else:
#         swapout[val] = [key]
# print(swapout)