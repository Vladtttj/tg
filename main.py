import telebot # Імпортуємо бібліотеку для розробки Телеграм-бота
import products # Імпортуємо власний модуль products, у якому зберігаються словники з продуктами, дієтами та користувачами
bot = telebot.TeleBot('7250237224:AAH1pafHNzlCx0kWKWAnOfjv3uM3ZDQ_meo') # Створюємо об'єкт бота, передаючи токен від BotFather
@bot.message_handler(commands=['start']) # Обробник команти старт
def send_welcome(message): # функція, яка повідомляє

    bot.reply_to(message, "Привіт! Вас вітає бот створений рутком програмування MSSUT. Тут ви можете дізнатись калорійніть певного продукту, для цього введіть назву продукту, пробіл,та кількість грам. Наприклад: тріска 150.\n Також за допомогою команд можна подивитись приклади раціону харчування на певну кількість калорій, для цього вводете / та кількість калорій, наприклад /1800") # Привітання і інструкція

@bot.message_handler(commands=list(products.diet.keys())) # Обробник динамічних команд, які є в словнику diet
def send_diet(message): # Функція для обробки дієти за кількістю калорій
    calorie_count = message.text.replace('/', '') # Видаляє /, щоб отримати тільки число
    if calorie_count in products.diet: # Перевірка, чи існує раціон на цю кількість калорій
        bot.reply_to(message,  products.diet[calorie_count]) # Якщо так — відповідаємо відповідним текстом дієти
    else:
        bot.reply_to(message, "Не знайдено раціону для цієї кількості калорій.") # Якщо ні — повідомлення про відсутність
@bot.message_handler(commands = ['Start_counting']) # Обробник команди Start_counting
def start_counting(message): # Функція для початку підрахунку калорій
    user_id = message.from_user.id # Отримуємо ID користувача, щоб зберегти його дані окремо
    products.users_calor[user_id]=0 # Створюємо для цього користувача запис з 0 калоріями
    print(products.users_calor) # Виводимо словник у консоль
@bot.message_handler(commands = ['review_counting']) # Обробник команди review_counting
def review_counting(message): # Функція для перегляду поточних калорій користувача
    user_id = message.from_user.id # Отримуємо ID користувача
    text = "На даний момент ви спожили: "+str(products.users_calor[user_id]) # Формуємо рядок з повідомленням про спожиті калорії
    bot.reply_to(message, text) # Відправляємо його користувачу

@bot.message_handler(func=lambda message: True) # Обробка будь-яких повідомлень крім команд
def echo_message(message): # Основна функція для розпізнавання продуктів і калорій
    user_id = message.from_user.id # Отримуємо ID користувача
    text_out=calculator(message.text, user_id) # Викликаємо функцію calculator з текстом і ID
    bot.reply_to(message, text_out) # Відправляємо відповідь з розрахунком


def calculator(text, user_id): # Функція для підрахунку калорій або додавання калорій вручну
    arr = text.split(" ") # Розділяємо текст на частини за пробілом: [назва продукту, грам]
    product_name= str.lower(arr[0]) # Перетворюємо назву продукту в нижній регістр
    if arr[0] == "Додати": # Якщо команда починається зі слова "Додати"
        try:
            products.users_calor[user_id]+= float(arr[1]) # Додаємо введене число до поточних калорій
            print(products.users_calor) # Виводимо в консоль
            return ("Додано") # Повідомлення про успішне додавання

        except:
            return ("Сталася помилка") # Якщо щось пішло не так (наприклад, не число) — помилка
    else:
        try:
            cal = str(float(products.products[product_name]) * int(arr[1]))+" калорій" # Обчислюємо калорії
            return (cal) # Повертаємо результат
        except:
            return ("Некоректно введене повідомлення, або даного продукту ще не має в нашій базі дани :(") # Якщо продукту нема або помилка

bot.polling(none_stop=True)# Запускаємо безперервне опитування Telegram-серверів