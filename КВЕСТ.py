import random

health = 100
mana = 50
inventory = []

def attack():
    damage = random.randint(10, 30)
    return damage

def magic():
    damage = random.randint(20, 40)
    return damage

def enemy_attack():
    damage = random.randint(5, 20)
    return damage

print("=== ВЫЖИТЬ В НПК ===")
print("Ты оказался в политехе.")

name = input("Как тебя зовут? ")
print("Привет,", name + "!")

print("\nТвоё здоровье:", health)
print("Твоя мана:", mana)

choice = input(f"\n {name}, ты видишь кабинет. Войти? (да/нет): ")

if choice == "да":
    password = "553"
    answer = input(f"{name}, введи начало пароля (три цифры, номер группы): ").lower().strip()

    if answer == password[0:3]:
        print("Дверь открылась!")
    else:
        print("Неверно. Дверь осталась закрытой.")
        exit()
        
    print("\nТам оказался злой препод")
    enemy1_health = 50

    while health > 0 and enemy1_health > 0:
        print("\nТвоё здоровье:", health)
        print("Твоя мана:", mana)
        print("Здоровье монстра:", enemy1_health)
        print("\n--- Твой ход ---")
        print("\n1 - Обычная атака")
        print("2 - СУПЕР атака")
        print("3 - Проверить инвентарь")

        action = input("Выбери действие: ")

        if action == "1":
            damage = attack()
            enemy1_health -= damage
            print(f"Ты нанёс {damage} урона!")

        elif action == "2":
            if mana >= 10:
                mana -= 10
                damage = magic()
                enemy1_health -= damage
                print("Ты использовал СУПЕР!")
                print(f"Ты нанёс {damage} урона!")
            else:
                print("Недостаточно маны!")
                continue 

        elif action == "3":
            if len(inventory) == 0:
                print(f"\n {name}, твой инвентарь пуст")
            else:
                print(inventory)
            continue 

        else:
            print("Неверный выбор!")
            continue

        if enemy1_health > 0:
            damage = enemy_attack()
            health -= damage
            print(f"Препод нанёс тебе {damage} урона!")

    if health <= 0:
        print(f"\n {name}, ты проиграл!")
        exit() 

    elif enemy1_health <= 0:
        print(f"\nМолодец, {name}, ты победил своего первого злого препода")

else:
    print("\nТы решил не заходить в кабинет.")
    print("Квест окончен. Ты выжил")
    exit() 

print("\nНачался обед")
choice2 = input(f"{name}, ты пойдешь обедать в столовую (1) или на улицу (2): ").strip()

if choice2 == "1": 
    print("Ты пришел в столовую")
    choice3 = input(f"\n{name}, остаться в очереди или уйти (уйти/остаться): ").lower().strip()
    
    if choice3 == "уйти":
        print("Ты остался голодным")
        health -= 10
        mana -= 5
    elif choice3 == "остаться":
        print("Ты получил сосиску в тесте")
        inventory.append("сосиска")
        print(f"Твой инвентарь: {inventory}")
    else:
        print('че')
        
    print("\nОбед закончен. Ты возвращаешься в кабинет...")

elif choice2 == "2":
    print("Ты пошел на улицу. Пообедал и вернулся.")
    health += 10 
    if health > 100: health = 100
    print(f"Твое здоровье: {health}")

else:
    print("Ты не пошел обедать.")
    health += 10 
    if health > 100: health = 100 
    print(f"Твое здоровье: {health}")


print("\nЗвонок на пару! Ты идешь в кабинет...")
print("На паре тебя ждет новый препод.")

choice = input(f"\n {name}, ты видишь кабинет. Войти? (да/нет): ")

if choice == "да":
    boss_name = 'Зловещий препод'
    boss_health = 80
    
    print(f"\nБой с {boss_name}!")
    print(f"Твое здоровье: {health}, Мана: {mana}")

    while boss_health > 0 and health >0:
        print("\n--- Твой ход ---")
        print("1 - Обычная атака")
        print("2 - СУПЕР атака")
        print("3 - Использовать сосиску")
        print("4 - Проверить инвентарь")
        
        action = input("Выбери действие: ").strip()
        
        if action == "1":
            damage = 10
            boss_health -= damage
            print(f"Ты ударил на {damage} урона! Здоровье босса: {boss_health}")
            
        elif action == "2":
            if mana >= 10: 
                damage = 25
                mana -= 10
                boss_health -= damage
                print(f"СУПЕР УДАР! Ты нанес {damage} урона! Здоровье босса: {boss_health}")
            else:
                print("Не хватает маны для супер удара!")
                continue
                
        elif action == "3":
            if "сосиска" in inventory:
                inventory.remove("сосиска") 
                health += 30 
                if health > 100: health = 100
                print(f"Ты съел сосиску и восстановил 30 HP! Твое здоровье: {health}")
            else:
                print("У тебя нет сосисок! ЛОХ.")
                
        elif action == "4":
            print(f"Твой инвентарь: {inventory}")
            continue 
            
        else:
            print("Неверный выбор!")
            continue

  
        if boss_health > 0:
            boss_damage = random.randint(10, 20)
            health -= boss_damage
            print(f"{boss_name} нанёс тебе {boss_damage} урона!")


    if health <= 0:
        print(f"\n{name}, ты проиграл зловещему преподу...")
        print("Квест окончен. Ты отчислен. БЕГОМ НА СВО")
    elif boss_health <= 0:
        print(f"\nПоздравляю, {name}! Ты победил {boss_name}!")
        print("Ты сдал сессию и идешь домой спать. КВЕСТ ОКОНЧЕН!!!!")

else:
    print("\nТы решил не идти на пару.")
    print("Квест окончен. Ты отчислен. БЕГОМ НА СВО")
