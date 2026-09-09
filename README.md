# Practical Work 5: Inheritance

This project is a practical work for the "Object-Oriented Programming" course.

## Description

The main objective of this practice is to learn how to use inheritance for creating classes in Python.

## Programs Included

### 1. Basic Inheritance (`task1.py`)
Creates a superclass `Animal` with a `speak()` method. A derived class `Dog` inherits from `Animal` and *overrides* the `speak()` method, replacing the standard text with a dog-specific behavior.

### 2. Method Overriding and Initialization (`task2.py`)
The `Shape` class provides a base template with an `area()` method returning `0`. The `Rectangle` class adds an `__init__` constructor that takes length and width. The `area()` method is completely overridden to calculate `length * width`.

### 3. Multiple Inheritance (`task3.py`)
Demonstrates Python's ability to inherit properties from multiple classes simultaneously. The `Eagle` class inherits from both `Bird` (inheriting the egg-laying method) and `Flyable` (flying ability). It also receives its own unique `hunt()` method, allowing the `Eagle` object to call all three methods.

## How to Compile and Run

Ensure you have Python 3 installed on your system. You can run any of the scripts directly from the terminal:

```bash
python3 task1.py
```

## Example Usage

**Task 1 (`task1.py`)**
```text
$ python3 task1.py
Dog barks
```

![Task 1 execution demonstration](screenshot1.png)

**Task 2 (`task2.py`)**
```text
$ python3 task2.py
Площа прямокутника: 50
```

![Task 2 execution demonstration](screenshot2.png)

**Task 3 (`task3.py`)**
```text
$ python3 task3.py
Bird lays eggs
Flyable flies
Eagle hunts
```

![Task 3 execution demonstration](screenshot3.png)

## Contributing

Contributions are welcome and appreciated! Here's how you can contribute:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please make sure to update tests as appropriate and adhere to the existing coding style.

## License

This project is licensed under the CSSM Unlimited License v2.0 (CSSM-ULv2). See the [LICENSE](LICENSE) file for details.
