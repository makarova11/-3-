N, C, K = int(input()), int(input()), int(input())
balance_page = N * C
page = (K - 1) // balance_page + 1
column = ((K - 1) % balance_page) // N + 1
string = ((K - 1) % balance_page) % N + 1
print(f'страница {page} столбец {column} строка {string}')