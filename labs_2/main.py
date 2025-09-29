import math
import heapq
# Ввод двух строковых значений
names = input('Імʼя двох вертикалей через пробіл: ').split()
# Ввод одного числового значения
weight = int(input('Вага ребра: '))

vertical = {}
while True:
	name = input('Імʼя вершин (Enter для завершення): ')
	if name == '':
		break
	weight = input('Вага ребра: ')
	if weight.isdigit():
		vertical[name] = int(weight)
	else:
		print('Вага має бути числом!')
print(vertical)