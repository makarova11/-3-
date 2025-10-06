time = int(input())
hours = time // 3600
rest = time - (hours * 3600)
minutes = rest // 60
seconds = rest % 60
print(hours, 'часов', minutes, 'минут', seconds, 'секунд')