import random
import string


# Level 1 Exercise
# Number 1
def random_user_id():
    char = string.ascii_lowercase + string.digits
    return "".join(random.choices(char, k=6))


print(random_user_id())


# Number 2
def user_id_gen_by_user():
    user_input = input("Enter number of chracters and number of is: ")
    num_chars, nums_id = map(int, user_input.split())
    chars = string.ascii_letters + string.digits
    ids = []
    for _ in range(nums_id):
        user_id = "".join(random.choices(chars, k=num_chars))
        ids.append(user_id)
    return "\n".join(ids)


print(user_id_gen_by_user())


# Number 3
def rgb_color_gen():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return f"rgb({r},{g},{b})"


print(rgb_color_gen())

# Level 3 Exo

# Number 1


def shuffle_list(lst):
    shuffled = lst[:]
    random.shuffle(shuffled)
    return shuffled


print(shuffle_list([4, 67, 8, 9, 5]))


# Number 2
def unique_random_numbers():
    return random.sample(range(10), 7)


print(unique_random_numbers())
