import random

word = ""
word_list = [
    "КНИГА",
    "МАШИНА",
    "ПЕСНЯ",
    "ПРОГРАММА",
    "ОКНО",
    "КОМПЬЮТЕР",
    "МУЗЫКА",
    "РАБОТА",
    "ЗЕРКАЛО",
    "КАРТИНА",
    "ВЕСЕЛО",
    "ШКОЛА",
    "ИГРАТЬ",
    "ТАНЦЕВАТЬ",
    "ЛЮБИМЫЙ",
    "ДОРОГА",
    "КРАСОТА",
    "ПУТЕШЕСТВИЕ",
    "СОБАКА",
    "КОШКА",
]


def get_word():
    word = random.choice(word_list).upper()
    return word


def display_hangman(tries):
    stages = [  # финальное состояние: голова, торс, обе руки, обе ноги
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / \\
                   -
                """,
        # голова, торс, обе руки, одна нога
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / 
                   -
                """,
        # голова, торс, обе руки
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |      
                   -
                """,
        # голова, торс и одна рука
        """
                   --------
                   |      |
                   |      O
                   |     \\|
                   |      |
                   |     
                   -
                """,
        # голова и торс
        """
                   --------
                   |      |
                   |      O
                   |      |
                   |      |
                   |     
                   -
                """,
        # голова
        """
                   --------
                   |      |
                   |      O
                   |    
                   |      
                   |     
                   -
                """,
        # начальное состояние
        """
                   --------
                   |      |
                   |      
                   |    
                   |      
                   |     
                   -
                """,
    ]
    return stages[tries]


def play(word):
    word = str(word)
    print(word)
    length = len(word)
    word_completion = '_' * length  # строка, содержащая символы _ на каждую букву задуманного слова
    word_completion = list(word_completion)
    proper_guess = False  # сигнальная метка
    guessed_letters = []  # список уже названных букв
    guessed_words = []  # список уже названных слов
    tries = 6  # количество попыток
    print("Давайте играть в угадайку слов!")
    print(display_hangman(tries))
    print(*word_completion)

    
    while tries > 0 and str(word_completion) != word:
        while proper_guess != True:
                guess = input('Введите букву или слово целиком. Используйте ЗАГЛАВНЫЕ буквы русского алфавита')
                if len(guess) == 1:
                    if guess in guessed_letters:
                        print("Эту букву вы уже проверяли!")
                        break
                    if ord(guess) < 1040 or ord(guess) > 1072:
                        print("Вы можете использовать только русскую раскладку и только заглавные буквы")
                    else:
                        proper_guess == True 
                        break
                elif guess in guessed_words:
                    print("Это слово вы уже проверяли!")
                else:
                    counter = 0
                    for i in guess:
                        if ord(i) < 1040 or ord(i) > 1072:
                            counter += 1
        
                    if counter > 0:
                        proper_guess == False
                        print('Вы можете использовать только русскую раскладку и только заглавные буквы')
                    else:
                        proper_guess == True
                        break

    # теперь часть кода для proper_guess = True             

        if len(guess) == 1:
            if guess in word:
                for i in range(length):
                    if word[i] == guess:
                        word_completion[i] = guess
                        guessed_letters += guess
                print(*word_completion)
                print("Ййййеееесть такая буква! Круто же!")
            else:
                guessed_letters += guess
                tries -= 1
                print("К сожалению такой буквы нет..")
                print(display_hangman(tries))
        else:
            if guess == word:
                print("Поздравляем, вы угадали слово! Вы победили!")
                word_completion = word
                print(word_completion)
            elif guess != word:
                print("Неверно. Было загадано другое слово!")
                guessed_words += guess
                tries -= 1
                print(display_hangman(tries))

    if tries == 0:
        print(f"Вы исчерпали свои попытки. Было загадано слово {word}")
    elif word_completion == word:
        print("Поздравляем, вы угадали слово! Вы победили!")


a = get_word()
play(a)