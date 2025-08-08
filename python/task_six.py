new_number = 1

for number in range(1, 11):
	for num in range(1, 6):
		if number % 4 == 0:
			number *= new_number
			print(number, end = '')
	new_number =1

