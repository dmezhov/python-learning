# Моя первая программа
#1
print("Дима")
print("Инженер тестирования")
print("QA Automation")

#2
print("Дима\nИнженер тестирования\nQA Automation")
#3
print("10", "30", "00", sep=":")

#4
print("Тест пройден")   
print("OK")
print("Статус")
print("Ответ:", 200)
      #Пропущена закрывающая кавычка
      #print с большой буквы
      #Слово записано без кавычек
      #нет закрывающей скобки

#5
print("==============================")
print("TEST RUN REPORT".center(31))
print("==============================")
passed = 15
failed = 2
skipped = 1
total = passed + failed + skipped
print("Passed:  " + str(passed))
print("Failed:  " + str(failed))
print("Skipped: " + str(skipped))
print("Total:   " + str(total))
print("==============================")

