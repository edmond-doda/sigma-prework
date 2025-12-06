def user_numbers():
    num_list = []
    while True:
        num = (input("Enter a number to add to the list (or enter 'done' to finish): "))
        if num.lower().strip() == 'done':
            break
        try:
            num = int(num)
            num_list.append(num)
        except ValueError:
            print("You did not enter an integer or the word 'done'")
    return num_list


number_list = sorted(user_numbers())
min_max = [number_list[0], number_list[-1]]

print(min_max)
