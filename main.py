from random import randint as random

list1 = [4, 1, 9, 8, 8, 5, 4, 18, 3, 19]
list2 = [14, 2, 1, -3, 7, 8, 17, -20, 1, 18]

# 1
def generate_list_with_random_numbers(len_list, min, max):
    return [random(min, max) for _ in range(len_list)]

print(generate_list_with_random_numbers(10, 5, 10))


# 2
def max_value_from_list(_list):
    max_val = _list[0]
    for value in _list:
        if value > max_val:
            max_val = value
    return max_val

print(max_value_from_list(list1))


# 3
def same_value_in_list(_list):
    return len([i for i in _list if _list.count(i) > 1])

print(same_value_in_list(list1))


# 4
def list_with_positive_numbers(_list):
    return [i for i in _list if i > 0]

print(list_with_positive_numbers(list2))


# 5
def list_with_odd_numbers(_list):
    return [i for i in _list if i % 2 != 0]

print(list_with_odd_numbers(list1))


# 6
def list_with_uniq_numbers(list1, list2):
    return [*[i for i in list1 if list1.count(i) == 1], *[i for i in list2 if list2.count(i) == 1]]

print(list_with_uniq_numbers([123, 32, 48, 1879, 49, 23, 32, 123], [123, 32, 48, 1879, 49, 23, 32, 123]))
