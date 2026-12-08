from erlangenaihubdemo.foo import random_number_generator, another_function


def test_random_number_generator():
    result = random_number_generator()
    assert type(result) == int, "The result should be an integer."

def test_new_function():
    assert another_function() == "Hello, World!", "The function should return 'Hello, World!'"