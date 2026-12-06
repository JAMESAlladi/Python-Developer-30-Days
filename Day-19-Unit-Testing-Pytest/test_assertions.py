# Day 19 - Pytest Assertions

# 1. Testing equality
def test_equal():
    assert 10 == 10


# 2. Testing inequality
def test_not_equal():
    assert 10 != 20


# 3. Testing greater than
def test_greater_than():
    assert 20 > 10


# 4. Testing less than
def test_less_than():
    assert 5 < 10


# 5. Testing True
def test_true():
    assert True


# 6. Testing False
def test_false():
    assert not False


# 7. Testing membership
def test_membership():
    fruits = ["Apple", "Banana", "Mango"]
    assert "Apple" in fruits


# 8. Testing string content
def test_string():
    message = "Python Testing"
    assert "Python" in message


# 9. Testing list length
def test_list_length():
    numbers = [10, 20, 30, 40]
    assert len(numbers) == 4


# 10. Testing a condition
def test_even_number():
    number = 8
    assert number % 2 == 0
