# 1 
"""
text = input("Введите строку: ")
words = text.split()
lw= max(words, key=len)
print("Самое длинное слово: ",lw)
print("Длина: ", len(lw))
"""
#2 
"""
text = input("Введите строку: ")
words = text.split(';')
lw= max(words, key=len)
print("Самое длинное слово: ",lw)
print("Длина: ", len(lw))
"""
#3
"""
text = input("Введите строку: ")
delimiter = input("Введите знак: ")
words = text.split(delimiter)
lw= max(words, key=len)
print("Самое длинное слово: ",lw)
print("Длина: ", len(lw))
"""

#4
"""
text = input("Введите строку: ")
word = input("Введите слово для поиска: ")

if word in text:
    print(f"Слово '{word}' ну нашел получается")
else:
    print(f"Слово '{word}'  обознались, нет слова")
"""

#5
text = input("Введите предложение: ")
words = text.split()
count = len(words)
print("Количество слов в предложении:", count)

