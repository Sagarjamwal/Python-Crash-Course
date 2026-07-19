glossary={"variable":"A variable is a name that is given to a value and can be referred to later",
          "loops":"A loop is a programming thing that repeats itself until a certain codition is met",
          "list":"A list is a collection of items in a particular order",
          "dictionary":"A dictionary is a collection of key-value pairs",
          "tuple":"A tuple is a collection of items that cannot be changed",
          "python":"Is a programming language "}
print("Glossary,\n")
for k,v in glossary.items():
    print(f"\n {k.title()}: {v}")

