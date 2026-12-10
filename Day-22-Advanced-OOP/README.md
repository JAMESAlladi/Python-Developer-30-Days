# Day 22 – Advanced Object-Oriented Programming in Python

## Overview

Today I practised five object-oriented programming concepts in Python: inheritance, encapsulation, polymorphism, abstraction, and magic methods.

Object-oriented programming organizes code into **classes** and **objects**. A class describes how a kind of object behaves, and an object is an instance of that class.

## Files

| File | Concept |
|---|---|
| `01_inheritance.py` | Reusing attributes and methods with parent and child classes |
| `02_encapsulation.py` | Keeping data inside a class and controlling how it is changed |
| `03_polymorphism.py` | Calling the same method on different kinds of objects |
| `04_abstraction.py` | Defining required behavior with an abstract class |
| `05_magic_methods.py` | Customizing how objects work with built-in Python operations |

## 1. Inheritance

Inheritance lets a child class reuse attributes and methods from a parent class.

In `01_inheritance.py`, `Employee` is the parent class and `Developer` is the child class. `Developer` calls `super().__init__()` to initialize the employee’s name and salary, then adds a programming language of its own.

```python
class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language
```

This avoids duplicating the employee setup in the `Developer` class.

## 2. Encapsulation

Encapsulation keeps related data and behavior together in a class. It also provides methods for working with data in a controlled way.

In `02_encapsulation.py`, `BankAccount` stores the balance in `__balance`. The `deposit()`, `withdraw()`, and `display_balance()` methods provide ways to update or view it. The methods also check that deposits and withdrawals use valid amounts.

Python’s double underscore triggers **name mangling**. It helps prevent accidental access to an attribute, but it does not make the value completely inaccessible.

## 3. Polymorphism

Polymorphism means that different objects can respond to the same method call in their own ways.

In `03_polymorphism.py`, `Dog`, `Cat`, and `Cow` each define a `speak()` method. The loop can call `speak()` on every animal without needing to know which class each object belongs to.

```python
for animal in animals:
    animal.speak()
```

Each class provides its own sound.

## 4. Abstraction

Abstraction describes what an object must do while leaving the details to its concrete classes.

In `04_abstraction.py`, `Shape` is an abstract base class. Its abstract `area()` method must be implemented by subclasses such as `Rectangle` and `Circle`. Python prevents creating a `Shape` object until the abstract method is implemented.

The loop can then call `area()` on each shape.

## 5. Magic Methods

Magic methods, also called special methods, let custom objects work with Python syntax and built-in functions.

In
