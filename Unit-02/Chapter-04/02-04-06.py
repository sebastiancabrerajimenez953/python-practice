try:
    colour = input().strip().lower()
except EOFError:
    colour = ""

if colour == 'green':
    print('proceed')
elif colour == 'yellow':
    print('prepare to stop')
elif colour == 'red':
    print('stop')
else:
    print('proceed with caution')