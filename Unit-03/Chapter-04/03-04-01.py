again = 'yes'

while again == 'yes':
    num1 = int(input('Enter the first number: '))
    num2 = int(input('Enter the second number: '))

    total = num1 + num2

    print('The sum is:', total)

    again = input('Would you like to run again? (yes/no): ')

print('The program ended')