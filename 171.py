lst=[]
for i in range(3):
	sub_lst = [] # создаем пустой подсписок
	for j in range(1, 4):
		sub_lst.append(j) # добовляем элементы в список
	lst.append(sub_lst)
print(lst)