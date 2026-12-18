def outer(a, b):
    def inner():
        return a + b
    return inner


add_fn = outer(4, 6)
print(add_fn())