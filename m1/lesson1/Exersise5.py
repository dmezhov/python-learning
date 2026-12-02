response_time_ms = 0

hours = response_time_ms // 3600
ostatok_hours = response_time_ms % 3600
minuts = ostatok_hours // 60
seconds = ostatok_hours % 60


print("Длительность прогона:", hours, "ч", minuts, "мин", seconds, "с")
