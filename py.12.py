def commission(func):
    def wrapper(balance, amount):
        amount = amount + 1

        if balance >= amount:
            return func(balance, amount)
        else:
            return "Not enough money!"

    return wrapper


@commission
def transaction(balance, amount):
    return balance - amount


print(transaction(100, 50))
print(transaction(50, 100))
def count_calls(func):
    count = 0

    def wrapper():
        nonlocal count
        count += 1
        print("Function called:", count, "times")
        return func()

    return wrapper


@count_calls
def say_hello():
    print("Hello!")


say_hello()
say_hello()
say_hello()