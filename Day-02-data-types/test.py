
# ============================================================
# 1. COMMENTS IN PYTHON
# ============================================================

# Single-line comment
print("# This is a single-line comment")

# Multiline text using triple double quotes
"""
This is a multiline string.
Triple quotes are commonly used for multiline strings
and documentation (docstrings).
"""

# Multiline text using triple single quotes
'''
This is also a multiline string.
We can use either triple single or double quotes.
'''

print('''This is an example of a multiline string.''')
print("""This is another example of a multiline string.""")


# ============================================================
# 2. VARIABLES AND BASIC DATA TYPES
# ============================================================

name = "Gaurav"       # String data type
age = 25              # Integer data type
weather = 31.2        # Float data type

print(name)
print(age)
print(weather)

# Check the data type using type()
print(type(name))      # <class 'str'>
print(type(age))       # <class 'int'>
print(type(weather))   # <class 'float'>


# ============================================================
# 3. COMPLEX DATA TYPE
# ============================================================

a = 5 + 3j

print(a)               # Output: (5+3j)
print(a.real)          # Output: 5.0 (Real part)
print(a.imag)          # Output: 3.0 (Imaginary part)

# Complex number addition
x = 2 + 4j
y = 3 + 5j

print(x + y)           # Output: (5+9j)


# ============================================================
# 4. STRING METHODS
# ============================================================

name = "Gaurav"

print(name.upper())    # Convert string to uppercase
print(name.lower())    # Convert string to lowercase
print(name.title())    # Convert string to title case

# String concatenation (joining two strings)
first_name = "Gaurav"
last_name = "halnawar"

full_name = first_name + " " + last_name

print(full_name)       # Output: Gaurav halnawar

# String formatting using f-strings
print(f"My name is {name} and my age is {age}.")


# ============================================================
# 5. SEQUENCE DATA TYPES
# ============================================================

# List: Ordered and mutable collection.
# Lists allow duplicate values and different data types.

list_example = [1, "a", True]

print(list_example)

list_example.append(100)   # Add an item
print(list_example)


# Tuple: Ordered and immutable collection.
# Tuples allow duplicate values and different data types.

tuple_example = (1, "a", True)

print(tuple_example)


# Range: Immutable sequence of numbers.

range_example = range(5)

print(range_example)        # Output: range(0, 5)
print(list(range_example))  # Output: [0, 1, 2, 3, 4]


# ============================================================
# 6. MAPPING DATA TYPE
# ============================================================

# Dictionary: Mutable collection of key-value pairs.
# Keys must be unique.

dict_example = {
    "name": "Gaurav",
    "age": 25
}

print(dict_example)

# Access dictionary values
print(dict_example["name"])

# Add a new key-value pair
dict_example["city"] = "Pune"

print(dict_example)


# ============================================================
# 7. SET DATA TYPES
# ============================================================

# Set: Mutable and unordered collection of unique elements.
# Duplicate values are automatically removed.

set_example = {1, 2, 3, 3, 4}

print(set_example)

# Add an element
set_example.add(5)

print(set_example)


# Frozenset: Immutable version of a set.

frozenset_example = frozenset({1, 2, 3})

print(frozenset_example)


# ============================================================
# 8. BOOLEAN DATA TYPE
# ============================================================

# Boolean represents True or False values.

is_trainer = True

print(is_trainer)
print(type(is_trainer))     # <class 'bool'>


# ============================================================
# 9. BINARY DATA TYPES
# ============================================================

# Bytes: Immutable sequence of bytes.

bytes_example = b"hello"

print(bytes_example)
print(type(bytes_example))


# Bytearray: Mutable sequence of bytes.

bytearray_example = bytearray(5)

print(bytearray_example)

# Modify an element
bytearray_example[0] = 65

print(bytearray_example)


# Memoryview: Provides access to the memory of
# another binary object without copying it.

memory_view_example = memoryview(b"hello")

print(memory_view_example)
print(memory_view_example[0])  # Output: 104 (ASCII value of h)


# ============================================================
# 10. NONE DATA TYPE
# ============================================================

# None represents the absence of a value.

none_example = None

print(none_example)
print(type(none_example))    # <class 'NoneType'>


# ============================================================
# 11. MUTABLE AND IMMUTABLE DATA TYPES
# ============================================================

"""
Mutable objects:
Objects that can be modified after creation.

Examples:
- list
- dict
- set
- bytearray

Immutable objects:
Objects that cannot be modified after creation.
Any apparent modification creates a new object.

Examples:
- int
- float
- complex
- str
- tuple
- range
- frozenset
- bytes
- bool
- NoneType
"""


# ============================================================
# 12. TYPE CONVERSION (TYPE CASTING)
# ============================================================

"""
Type conversion means converting one data type into another.

Some commonly used conversion functions are:
- int()
- float()
- str()
- list()
- tuple()
- set()
- bool()
"""

# String to integer
number = "25"
converted_integer = int(number)

print(converted_integer)
print(type(converted_integer))  # <class 'int'>


# Integer to float
age = 25
converted_float = float(age)

print(converted_float)          # Output: 25.0


# Integer to string
number = 100
converted_string = str(number)

print(converted_string)
print(type(converted_string))   # <class 'str'>


# List to tuple
my_list = [1, 2, 3]
converted_tuple = tuple(my_list)

print(converted_tuple)


# Tuple to list
my_tuple = (1, 2, 3)
converted_list = list(my_tuple)

print(converted_list)


# List to set (removes duplicate values)
numbers = [1, 2, 2, 3, 3, 4]
converted_set = set(numbers)

print(converted_set)


# ============================================================
# END OF PYTHON BASICS
# ============================================================
