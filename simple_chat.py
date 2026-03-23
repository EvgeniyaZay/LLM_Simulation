from data_utils import data

max_words = int(input("Введите максимальное количество слов в строке: "))
threshold = int(input("Введите порог вероятности: "))
threshold = threshold / 100

def generate_answer(data, max_words, threshold):
    result_words = []
    for word, probability in data:
        if probability > threshold:
            result_words.append(word)
            if len(result_words) >= max_words:
                break
    result_string = " ".join(result_words)
    return result_string

while True:
    user_message = input("Введите сообщение: ")

    if user_message == "--break":
        print("До свидания!")
        break

    bot_answer = generate_answer(data, max_words, threshold)
    print(f"Чат-бот: {bot_answer}")
