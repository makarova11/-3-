import math
a, b, c = float(input()), float(input()), float(input())
cos_1 = (b**2 + c**2 - a**2) / (2 * b * c)
cos_2 = (a**2 + c**2 - b**2) / (2 * a * c)
cos_3 = (b**2 + a**2 - c**2) / (2 * b * a)
a_a = math.degrees(math.acos(cos_1))
a_b = math.degrees(math.acos(cos_2))
a_c = math.degrees(math.acos(cos_3))
print(a_a, a_b, a_c, sep='\n')