from erlangenaihubdemo.foo import random_number_generator

def test_random_number_generator():
    result = random_number_generator()
    assert type(result) == int, "The result should be an integer."
    