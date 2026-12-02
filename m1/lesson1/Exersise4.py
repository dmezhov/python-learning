all_case = 250
failed_case = 12
missing_case = 7

passed_case = all_case - failed_case - missing_case
percent_passed = passed_case / all_case * 100

print("Пройдено кейсов:", passed_case)
print("Процент пройденных кейсов:", percent_passed, "%")
print("Проваленные кейсы:", failed_case)
print("Пропущенные кейсы:", missing_case)