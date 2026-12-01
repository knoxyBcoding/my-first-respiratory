leg = int(input("Enter the length of the side? "))
number = 1
for i in range(leg):
    if number == 1 or number == leg:
          print('* ' * (leg - 1) + '*')
          number += 1
    else:
        print('* ' + '  ' * (leg - 2) + '*')
        number += 1
 
