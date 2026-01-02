print('Hydrangea!', 'Please enter the password', sep='\n')
while input() != 'Reewski': 
    print('Wrong password. Bye :)') # я считаю тут должна быть 1 попытка, иначе стреляю
    break
else:
     print('Correct. Please, enter a natural number')
n = int(input())
while n <= 0:
    print('I said "natural", you freaking moron')
    n = int(input()) #ждем пока раздуплится и поймет что такое натуральное число
print('enter', n, "integer numbers")
list=[]
while len(list) != n: #накапливаем, пока в листе не будет n целых чисел
    num = input()
    try:
        list.append(int(num))
    except ValueError:
        print('Enter a number, please :)') # вежливо пропускаем введенный булшит
        pass
print('Great! Now choose the task from menu:')
print()
print("0. Find the maximum value", "1. Find the minimum value", "2. Swap minimum and maximum values", sep='\n')
option = int(input())
while option not in [0, 1, 2]:
    print("option is not found. Please print 0, 1 or 2") # терпение заканчивается, но вдруг он промахнулся)
    option = int(input())
else: 
    if option == 0:
        print('Maximum value is', max(list))
    elif option == 1:
        print('Minimum value is', min(list))
    else:
        x = list.index(max(list))
        y = list.index(min(list))
        list[x], list[y] = list[y], list[x]
        print(list)

    