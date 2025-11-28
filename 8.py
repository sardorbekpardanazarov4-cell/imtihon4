def calculate_product(numbers_str):
    
    nums = numbers_str.split()

    
    nums = [int(n) for n in nums]

    
    product = 1
    for n in nums:
        product *= n

    return product
assert calculate_product("2 3 4 5 6 7 8 9 10 11") == 39916800
assert calculate_product("1 2 3") == 6
assert calculate_product("5") == 5
assert calculate_product("-2 4") == -8
assert calculate_product("1 0 100") == 0


