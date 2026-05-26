lst1 = []
lst2 = ['a', 'b', 'c']
for i in range(2): # ЧИСЛА В РАДИУСЕ 2
	sub_lst = [] # ДОБОВЛЯЕМ СПИСОК
	for j in lst2:
		sub_lst.append(j) # ДОБОВЛЯЕТ СПИСОК В КОНЕЦ
	lst1.append(sub_lst)
print(lst1) # выводит список 2 списками внутри