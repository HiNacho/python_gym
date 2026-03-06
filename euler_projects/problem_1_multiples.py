"""If we list all the natural numbers below  that are multiples of 3 or 5, we get  and . The sum of these multiples is .

Find the sum of all the multiples of  or  below ."""

total = 0

for number in range(1,1000):
    if number % 3 == 0 or number % 5 == 0:
        total = total + number

print(total)

# or

total = sum(number for number in range(1000) if number % 3 == 0 or number % 5 == 0)
print(total)