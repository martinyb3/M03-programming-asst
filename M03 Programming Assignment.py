#7.4
things = ["mozzarella", "cinderella", "salmonella"]

#7.5
things[1] = things[1].capitalize()
print(things)

#7.6
things[0] = things[0].upper()
print(things)

#7.7
things.pop(2)
print(things)

#9.1
def good():
    return(["Harry", "Ron", "Hermione"])

print(good())

#9.2
def get_odds():
    for number in range(10):
        if number % 2 != 0:
            yield number

count = 0
for value in get_odds():
    count += 1
    if count == 3:
        third_value = value
        break

print(third_value)