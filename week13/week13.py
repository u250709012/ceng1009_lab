# def letterTable(text):
#     alphabet = "abcçdefgğhıijklmnoöprsştuüvyz"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#             else:
#                 count[ch] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
#
# sentence = input("Enter a sentence: ")
# letterTable(sentence)


# def add_fruit(inventory,fruit,quantity=0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory,"strawberries",10)
# print("strawberries" in new_inventory)
# print(new_inventory)
# add_fruit(new_inventory,"strawberries",25)
# print(new_inventory)
#
# add_fruit(new_inventory,"bananas")
# for key, value in new_inventory.items():
#     print(key,value)


# def translater(sentence):
#     Pirate = {"sir": "mattey", "hotel": "fleabag inn",
#               "student": "swabbie", "boy": "matey",
#               "madam": "proud beauty",
#               "professor": "foul biaggart", "hello": "avast",
#               "students": "swabbies"}
#     result = []
#     for word in sentence.split():
#         if word in Pirate:
#             result.append(Pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
# print(translater("hello there students"))


# grades =  {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#             "Zeynep": [90, 88, 95]}
#
# def average(scores):
#     total = 0
#     for score in scores:
#         total += score
#     return total / len(scores)
#
# def getGrade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
#
# def reportGrades(grades):
#     for name in grades:
#         avg = average(grades[name])
#         print(name, round(avg, 1), getGrade(avg))
#
#
# def topStudents(scores):
#     best = None
#     for name in scores:
#         if best is None or average(scores[name]) > average(scores[best]):
#             best = name
#     return best
#
# reportGrades(grades)
# print("en yüksek ortalama", topStudents(grades))




