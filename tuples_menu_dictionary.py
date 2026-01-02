print(f'Задание 1.1 - Есть три кортежа целых чисел.\n'
      f'Необходимо найти элементы, которые есть во всех кортежах.')
t1 = (1,2,3,4)
t2 = (5,6,3,4)
t3 = (7,8,3,4)
set1 = set(t1) #преобразование кортежей в множества
set2 = set(t2)
set3 = set(t3)
set_intersection = set1 & set2 & set3  #операция пересечения
print(f'- Одинаковые элементы 3х кортежей = {set_intersection}')
print()



print(f'Задание 1.2 - Есть три кортежа целых чисел.\n'
      f'Необходимо найти элементы, которые уникальны для каждого списка.')
t4 = (0,1,2,3,4)
t5 = (5,6,3,4,-1)
t6 = (7,8,3,-2,4)
set4 = set(t4)
set5 = set(t5)
set6 = set(t6)
intersection_45 = set4 & set5 #3,4 - совпадения двух множеств
#надо исключить эти же совпадения из 3го множества(операция вычитания):
dif6 = set6 - intersection_45 #8,-2,7
#нахождение уникальных значений первых двух множеств(операция симметричной разности):
sym_dif_45 = set4 ^ set5 #0,1,-1,2,5,6
#объединение уникальных значений трех множеств(операция объединения):
set_union = dif6 | sym_dif_45
print(f'- Уникальные элементы 3х кортежей = {set_union}')
print()


print(f'Задание 1.3 - Есть три кортежа целых чисел.\n'
      f'Необходимо найти элементы, которые есть в каждом из кортежей\n'
      f'и находятся в каждом из кортежей на той же позиции.')
t7 = (1,2,3,4)
t8 = (5,6,3,4)
t9 = (4,7,3,8)
#min_length = min(len(t7), len(t8), len(t9)) - если кортежи разной длины
lst = []
#for i in range(min_length): - если кортежи разной длины
for i in range(len(t7)):
    if t7[i] == t8[i] == t9[i]:
        lst.append(t7[i])
print(f'- Значения совпадающих элементов на одинаковых позициях = {lst}')
print()


print(f'Задание 2.2 - Создать программу "Англ-фр словарь".\n'
      f'Нужно хранить слово на англ.яз и его перевод на фр.яз.\n'
      f'Требуется реализовать возможность добавления, удаления, поиска, замена данных.\n'
      f'Используйте словарь для хранения информации.')
dictionary = {'madness shared by two':'folie a deux',
              'anxiety':'anxiete',
              'therapy':'therapie'}
print(f'**** Словарь: {dictionary} ****')
while True:
    request = input(f'- Выберите действие со значением словаря:\n'
                    f'\'1\' - добавить\n'
                    f'\'2\' - удалить\n'
                    f'\'3\' - найти\n'
                    f'\'4\' - заменить\n'
                    f'\'5\' - вывести все слова на английском\n'
                    f'\'6\' - вывести все слова на французском\n'
                    f'Номер действия: ')
    match request:
        case '1':
            dictionary.update({input('Введите слово на англ.яз. : '): input('Введите слово на фр.яз. : ')})
        case '2':
            delete = input(f'Очистить весь список? \'yes\'/\'no\' ')
            match delete:
                case 'yes':
                    dictionary.clear()
                case 'no':
                    del dictionary[input('Введите удаляемое слово на англ.яз. : ')]
        case '3':
            find = input('Найти английское или французское слово? \'en\'/\'fr\' : ')
            match find:
                case 'fr':
                    find_from_english = input('Введите перевод на английском: ')
                    print(f'Искомое слово на французском: {dictionary[find_from_english]}')
                case 'en':
                    find_from_french = input('Введите перевод на французском: ')
                    for key, value in dictionary.items():
                        if value == find_from_french:
                            print(f'Искомое слово на английском: {key}')
        case '4':
            replace = input('Заменить английское или французское слово? \'en\'/\'fr\' : ')
            match replace:
                case 'fr':
                    key_english = input('Введите перевод на английском: ')
                    dictionary.update( {key_english : input('Введите замену: ')} )
                case 'en':
                    value_french = input('Введите перевод на французском: ')
                    replace_en_key = None
                    for key, value in dictionary.items(): # нахождение нужного ключа без изменения словаря
                        if value == value_french:
                            replace_en_key = key
                    if replace_en_key is not None:# изменение словаря вне итерации
                        del dictionary[replace_en_key]
                        dictionary[input('Введите замену: ')] = value_french
        case '5':
            print(f'Все слова на английском: {list(dictionary.keys())}')
        case '6':
            print(f'Все слова на французском: {list(dictionary.values())}')
    print()
    print(f'**** Словарь: {dictionary} ****')
    print()