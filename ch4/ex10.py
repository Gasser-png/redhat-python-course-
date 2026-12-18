def outer_lambda_closure(a, b):
    return lambda: a + b


add_closure = outer_lambda_closure(4, 6)
print(add_closure())  # 10


def outer_lambda_params():
    return lambda a, b: a + b


add_params = outer_lambda_params()
print(add_params(4, 6))