import random

Joke_english = ["Why don't scientists trust atoms? Because they make up everything.",
"Why did the scarecrow win an award? Because he was outstanding in his field.",
"Why don't skeletons fight each other? They don't have the guts.",
"What do you call fake spaghetti? An impasta.",
"How do you organize a space party? You planet.",
"Why did the math book look sad? Because it had too many problems.",
"What do you call cheese that isn't yours? Nacho cheese.",
"Why did the bicycle fall over? Because it was two-tired.",
"What do you call an alligator in a vest? An investigator.",
"Why did the golfer bring two pairs of pants? In case he got a hole in one.",
"Why can't you give Elsa a balloon? Because she will let it go.",
"How does a penguin build its house? Igloos it together.",
"Why don't some couples go to the gym? Because some relationships don't work out.",
"What do you call a bear with no teeth? A gummy bear.",
"Why was the math book sad? It had too many problems.",
"What do you call a fish with no eyes? Fsh.",
"Why don't eggs tell jokes? They'd crack each other up.",
"What do you call a factory that makes good products? A satisfactory.",
"How does the ocean say hi? It waves.",
"Why did the coffee file a police report? It got mugged."]

Joke_russion = ["Почему ученые не доверяют атомам? Потому что из них состоит все",
"Почему пугало получило награду? Потому что он был выдающимся в своей области",
"Почему скелеты не дерутся друг с другом? У них нет смелости",
"Как вы называете фальшивые спагетти? Импаста",
"Как вы организуете космическую вечеринку? Ваша планета",
"Почему учебник по математике выглядел грустным? Потому что в нем было слишком много задач",
"Как вы называете сыр, который не ваш? Сыр начо",
"Почему велосипед упал? Потому что у него было две шины",
"Как вы называете аллигатора в жилете? Следователя",
"Почему гольфист принес две пары брюк? На случай, если он продырявит одну",
"Почему вы не можете подарить Эльзе воздушный шарик? Потому что она его отпустит",
"Как пингвин строит свой дом? Вместе строят иглу",
"Почему некоторые пары не ходят в спортзал? Потому что некоторые отношения не складываются",
"Как назвать медведя без зубов? Мармеладным мишкой",
"Почему учебник математики был грустным? В нем было слишком много проблем",
"Как назвать рыбу без глаз? Тьфу",
"Почему яйца не рассказывают анекдоты? Они бы друг друга подкалывали",
"Как назвать фабрику, которая производит хорошие продукты? Удовлетворительной",
"Как океан говорит привет? Он машет",
"Почему кофе подал заявление в полицию? Его ограбили"]

Joke_Ukrainian = ["Чому вчені не довіряють атомам? Тому що вони все вигадують.",
"Чому опудало виграло нагороду? Тому що воно було видатним у своєму полі.",
"Чому скелети не б'ються між собою? У них немає сміливості.",
"Як називають фальшиві спагеті? Імпаста.",
"Як організувати космічну вечірку? Плануйте її.",
"Чому підручник з математики виглядав сумним? Тому що у нього було занадто багато проблем.",
"Як називається сир, який не належить тобі? Сір начо.",
"Чому велосипед впав? Тому що він був занадто втомлений.",
"Як називають алігатора в жилеті? Інвестигатор.",
"Чому гольфіст взяв з собою дві пари штанів? На випадок, якщо він зробить 'дірку з одного удару'.",
"Чому не можна дати Елсі повітряну кульку? Тому що вона її відпустить.",
"Як пінгвін будує свій дім? Він зліплює його разом.",
"Чому деякі пари не ходять до спортзалу? Тому що деякі стосунки не працюють.",
"Як називається ведмідь без зубів? Желейний ведмідь.",
"Чому підручник з математики був сумним? У нього було занадто багато проблем.",
"Як називається риба без очей? Фш.",
"Чому яйця не розказують жарти? Вони б тріснули одне одного.",
"Як називається фабрика, що виробляє гарні продукти? Задовільна фабрика.",
"Як океан вітається? Він махає.",
"Чому кава подала заяву до поліції? Її пограбували."]

tuple = ('English', 'Russion', 'Ukrainian')


def jokes(func):
    def wrapper():
        print("Hello, lil bro")
        print("For jokes click on 'Enter'")
        print("For exit write 'stop'")
        print("And first of all choose language")
        print("                                                                   ")

        func()
        print("Bye bye")

    return wrapper

@jokes
def jokes_1():
    state = False
    language = input("Enter your language: ")
    if language in tuple:
        print("Okay bro, let's go")
    else:
        print(f"Sorry, language ({language}) is invalid")
        print("Please, restart the program and choose other language")
        state = True
    while state == False:
        if language == 'English':
            x = input()
            if x == "":
                print(random.choice(Joke_english))
            elif x == "stop":
                state = not state
            else:
                print(f"Sorry ({x}) is invalid")
        if language == 'Russion':
            x = input()
            if x == "":
                print(random.choice(Joke_russion))
            elif x == "stop":
                state = not state
            else:
                print(f"Sorry ({x}) is invalid")
        if language == "Ukrainian":
            x = input()
            if x == "":
                print(random.choice(Joke_Ukrainian))
            elif x == "stop":
                state = not state
            else:
                print(f"Sorry ({x}) is invalid")












jokes_1()
