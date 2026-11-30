# comparisions:
# Equal:                ==
# Not Equal:            !=
# Greater than:         >
# Less than:            <
# Greater or Equal:     >=
# Less or Equal:        <=
# Object identity:      is          line 52

language = 'Java'

# if language == 'Python':
#     print('True')

# if language == 'Python':
#     print('Language is Python')
# else:
#     print('No match')

# if language == 'Pyhton':
#     print('Laanguage is Python')
# elif language == 'Java':
#     print('Language is Java')
# elif language == 'Javascript':
#     print('Language is Javascript')
# else:
#     print('No match')

# and
# or
# not

user = 'Admin'
logged_in = False

if user == 'Admin' and logged_in:
    print('Admin Page')
else:
    print('Bad Creds')

if user == 'Admin' or logged_in:
    print('Admin Page')
else:
    print('Bad Creds')

if user == 'Admin' and not logged_in:     #here logged_in = false, so not logged_in changes it to True
    print('Admin Page')
else:
    print('Bad Creds')


# is

a = [1, 2, 3]
# b = [1, 2, 3]

# print(id(a))      #2419242721344
# print(id(b))      #2419242869440

# print(a is b)      # is operator return false since both obj have diff address in memory

b = a               # if b = a, then both will have same address which results in true
print(a is b)  


# loops

nums = [1, 2, 3, 4, 5]

for num in nums:
    print(num)

for num in nums:
    if num == 3:
        print('Found!')
        break
    print(num)

for num in nums:
    if num == 3:
        print('Found!')
        continue
    print(num)


# for i in range(10):          # prints 0 to 9 (which is 10 items)
#     print(i)


# for i in range(1,11):
#     print(i)

print('-----------while loops----------')

x = 0

# while x < 5:
#     print(x)
#     x += 1

while x < 5:
    if x == 3:
        break
    print(x)
    x += 1

# while True:          # to generate infinite loops and to exit press ctrl c
#     print(x)
#     x += 1