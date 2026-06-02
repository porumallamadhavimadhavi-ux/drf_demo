def message_decorator(func):

    def wrapper():

        print("hi amit")

        func()

        print("this is morning")

    return wrapper


@message_decorator
def greet():

    print('hello world')


def find_odd(func):

    def wrapper():

        numbers = func()

        print("printing odd")

        for i in numbers:

            if i % 2 != 0:
                print(i)

        return numbers

    return wrapper


def find_even(func):

    def wrapper():

        numbers = func()

        print("printing even")

        for i in numbers:

            if i % 2 == 0:
                print(i)

        return numbers

    return wrapper


@find_odd
@find_even
def main():

    """
    take 10 numbers as input from the list
    """

    return [1,2,3,4,5,6,7,8,9,10]


def find_numbers():
    """
    this function will return the list of all numbers

    :return:
    """
    numbers=[1,3,4,7,88,43,23,2,4,66,89]
    target_element=7
    return numbers, target_element


if __name__ == '__main__':

    greet()

    main()