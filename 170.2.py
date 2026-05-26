lst = [
	{
		'a': 1,
		'b': 2,
		'c': 3
	},
	{
		'a': 4,
		'b': 5,
		'c': 6
	},
	{
		'a': 7,
		'b': 8,
		'c': 9,
	},
]
for sub in lst:
	for key, values in sub.items(): # ключи и значения в элементры выводит
		print(key,values)