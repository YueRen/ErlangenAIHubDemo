from erlangenaihubdemo.foo import random_number_generator

def test_random_number_generator():
    x = random_number_generator()
    assert x == 4
