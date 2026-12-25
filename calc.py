name = input("Как тебя зовут ")
age = int(input("Сколько тебе лет? "))

print("Привет, ", name)
print ("Через 5 лет тебе будет:", age + 5)

if age >= 18:
    print("Ты уже совершеннолетний")
else:
    print("Ты еще подросток")