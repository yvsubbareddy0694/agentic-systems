

def get_even_numbers(numbers):
    for number in numbers:
        if number % 2 == 0:
            print(number, end=" ")


if __name__ == "__main__":
    numbers = input("Enter a list of numbers separated by commaces: ").split(",")
    numbers = [int(number) for number in numbers]
    get_even_numbers(numbers)