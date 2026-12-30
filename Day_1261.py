


import time

countdown = 3

while countdown > 0:
    print(f'{countdown} seconds remain...')
    time.sleep(1)
    countdown -= 1

print('The time is up!')