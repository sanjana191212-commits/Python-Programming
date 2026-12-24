def cube(number):
    return number*number*number
def is_divisible(number):
    if number %3 == 0:
        return cube(number)
    else: 
        return False
print(is_divisible(12))
print(is_divisible(7))