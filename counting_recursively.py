def count_up(target_num):
    # if target number drops below 0 I want to exit and stop the recursion
    if target_num < 0:
        return
    # I call count_up again with one less before I print anything
    count_up(target_num - 1)
    # I print on the way back up so the numbers come out from 0 to target number
    print(target_num)


def count_down(target_num):
    # now I want to stop calling the function once we drop below 0
    if target_num < 0:
        return
    # then i will print right away on the way down so the biggest number shows up first
    print(target_num)
    # and then I'll call the function again with one less until we hit the base case
    count_down(target_num - 1)


# my wee little test on bboth functions with 5 because why not
print("Counting up")
count_up(5)

print("Counting down")
count_down(5)