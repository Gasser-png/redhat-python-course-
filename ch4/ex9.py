def outer():
    def inner(a, b):
        return a + b
    return inner


add_fn = outer()
print(add_fn(4, 6))