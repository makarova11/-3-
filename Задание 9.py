att, comp, yds, td, intt = int(input()), int(input()), int(input()), int(input()), int(input())
res_1 = ((comp/att) - 0.3) * 5
res_2 = ((yds/att) - 3) * 0.25
res_3 = (td / att) * 20
res_4 = 2.375 - ((intt / att) * 25)
result = (res_1 + res_2 + res_3 + res_4) / 6 * 100
print(result)