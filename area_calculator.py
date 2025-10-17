import math

print('====================')
print(' Area calculator 📐 ')
print('====================')

print('1) triangle')
print('2) Rectangle')
print('3) Square')
print('4) Circle')
print('5) Quit')
print('')
choice = int(input('Choose a shape: '))
print('')
print('Shape: ', choice)

while choice < 1 or choice > 5:
    print('Invalid choice!')
    print('')
    choice = int(input('Choose a shape: '))
    print('')
    print('Shape: ', choice)

if choice == 1:
    base = float(input('Enter base: '))
    height = float(input('Enter height: '))
    area = height * base / 2
    print('')
    print('Area = ', area)
elif choice == 2:
    length = float(input('Enter length: '))
    width = float(input('Enter width: '))
    area = length * width
    print('')
    print('Area = ', area)
elif choice == 3:
    side = float(input('Enter side: '))
    area = side ** 2
    print('')
    print('Area = ', area)
elif choice == 4:
    radius = float(input('Enter radius: '))
    area = math.pi * radius ** 2
    print('')
    print('Area = ', area)
elif choice == 5:
    print('Goodbye!')
print('====================')
