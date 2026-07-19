dog={
    'animal':'dog',
    'kind':'A dog is a domesticated mammal of the family Canidae and the order Carnivora',
    'owner':'Mr.Jacob',
}
cat={
    'animal':'cat',
    'kind':'The cat is a small domesticated carnivorous mammal',
    'owner':'Mr.Jones'
}
horse={
    'animal':'horse',
    'kind':'A horse is a large, domesticated, hoofed mammal',
    'owner':'Miss.Anne'
}
pets=[dog,cat,horse]
for i in pets:
    print(f"Animal is {i['animal'].title()}")
    print(f"Owner is {i['owner'].title()}")
    print(f"Description:{i['kind'].title()}")
    print("*"*30)
