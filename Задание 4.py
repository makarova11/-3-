rubles, kopeka, count = map(int, input().split())
rubles2 = (rubles * count) + (kopeka * count // 100)
kopeika2 = kopeka * count % 100
print(f"{rubles2}руб. {kopei1ka2}коп.")