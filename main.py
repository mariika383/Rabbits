def rabbits(month):
    if month == 1 or month == 2:
        return 1

    previous = 1
    current = 1

    for i in range(3, month + 1):
        new = previous + current
        previous = current
        current = new

    return current

print(rabbits(10) * 2)