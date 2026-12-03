duration_seconds = 0

hours = duration_seconds // 3600
remaining_seconds = duration_seconds % 3600
minuts = remaining_seconds // 60
seconds = remaining_seconds % 60


print("Длительность прогона:", hours, "ч", minuts, "мин", seconds, "с")
