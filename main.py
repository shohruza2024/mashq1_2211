import random

# 1. 
print("1-masala:", random.randint(1, 100))


# 2. 
print("2-masala:", random.random())

# 3. 
lst = [10, 20, 30, 40, 50]
print("3-masala:", random.choice(lst))

# 4. 
even_num = random.randrange(2, 51, 2)
print("4-masala:", even_num)

# 5.
rand_list = [random.randint(1, 100) for _ in range(5)]
print("5-masala:", rand_list)


# 6. 
lst2 = [1, 2, 3, 4, 5, 6, 7]
random.shuffle(lst2)
print("6-masala:", lst2)


# 7. 
three_nums = random.sample(range(1, 11), 3)
print("7-masala:", three_nums)


# 8. 
result = random.choice(["yutdingiz", "yutqazdingiz"])
print("8-masala:", result)


# 9.
nums = [i for i in range(100, 201) if i % 5 == 0]
print("9-masala:", random.choice(nums))


# 10. 
rang = random.choice(["qizil", "yashil", "ko‘k"])
print("10-masala:", rang)
