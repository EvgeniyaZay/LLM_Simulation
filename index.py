N = int(input("Введите максимальное количество слов в строке: "))
threshold = float(input("Введите порог вероятности: "))

empty_list =  []

for i in range(3):
    i += 1

    word = input("Введите слово: ")
    probability = float(input("Введите вероятность (число): "))
    result = (word, probability)
    empty_list.append(result)

print(empty_list)

result_words = []
for item in empty_list:
    if item[1] > threshold:
        print(f"{item[0]}: {item[1]}")
        result_words.append(item[0])

        if len(result_words) >= N:
            break

result_string = " ".join(result_words)
print(result_string)