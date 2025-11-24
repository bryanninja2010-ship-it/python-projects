looped = 0
def get_numbers():
    if looped == 0:
        first = float(input("what is your first number? "))
        second = float(input("What is your second number? " ))
        numbers = {'second_number': second, 'first_number': first}
        return numbers
    else:
        return
def get_numbrs2():
    if looped >= 1:
        first = float(run)
        second = float(input("What is the next number? "))
        newnumbers = {'new_first': first, 'new_second': second}
        return newnumbers

def result(a, b):
    operation = input("What operation do you want to use (multiply/add/divide/subtract)? ")
    if operation == "multiply":
        ans = (a*b)
        return ans
    elif operation == "divide":
        ans = (a/b)
        return ans
    elif operation == "add":
        ans = (a+b)
        return ans
    elif operation == "subtract":
        ans = (a-b)
        return ans
    else:
        return "sorry buddy, you gotta write the words."
    
calculate = input("Do you want to use the calculator? (yes/no) ")

while calculate == "yes":
    if looped == 0:
        numbers = get_numbers()
        run = result(numbers['first_number'], numbers['second_number'])
        print(run)
        calculate = input("Do you want to continue? (yes/no) ")
        if calculate == "yes":
            looped += 1
    elif looped >= 1:
        newnumbers = get_numbrs2()
        ans = result(newnumbers['new_first'], newnumbers['new_second'])
        print(ans)
        calculate = input("Do you want to continue? (yes/no) ")
        if calculate == "yes":
            looped += 1

# this has to be crazy for my first day.