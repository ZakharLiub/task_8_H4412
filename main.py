# task_0

#for i in range(10):
    # print("Hi")
    # print(i)

# Task_1

# my_list = [67, 3.14, "name", True]
# interator = iter(my_list)
# print(interator)
# print(next(interator))
# print(next(interator))
# print(next(interator))
# print(next(interator))
# print(next(interator))

# Task_2

# my_list = [67, 3.14, "name", True]
# interator = iter(my_list)
# for i in interator:
#     print(i)

# Task_3

# class Counter:
#     def __init__(self, max_number):
#         self.i = 0
#         self.max_number = max_number
#     def __iter__(self):
#         self.i += 0
#         return self
#     def __next__(self):
#         self.i += 1
#         if self.i > self.max_number:
#             raise StopIteration
#         return self.i
# count = Counter(10)
# for i in count:
#     print(i)

#Task_4
def raise_to_the_degrees(number, degree):
    i = 0
    for _ in range(degree+1):
        yield number**i
        #i += 1
        i = i + 1

result = raise_to_the_degrees(2,3)
print(result)
for i in result:
    print(i)