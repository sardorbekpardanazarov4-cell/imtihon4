def sum_odd_and_even(numbers):
    even_sum = 0
    odd_sum = 0

    for num in numbers:
        if num % 2 == 0:
            even_sum += num
        else:
            odd_sum += num

    return [even_sum, odd_sum]


assert sum_odd_and_even([1, 2, 3, 4, 5, 6]) == [12, 9]
assert sum_odd_and_even([-1, -2, -3, -4, -5, -6]) == [-12, -9]
assert sum_odd_and_even([0, 0]) == [0, 0]
assert sum_odd_and_even([10, 5, 20, 1]) == [30, 6]
assert sum_odd_and_even([]) == [0, 0]


