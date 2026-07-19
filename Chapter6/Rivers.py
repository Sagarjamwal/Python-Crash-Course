rivers={"nile":"egypt",
        "ganga":"india",
        "amazon":"south america"}
for k,v in rivers.items():
    print(f"{k.title()} runs through {v.title()}")
for i in rivers.keys():
    print(i.title())
for j in rivers.values():
    print(j.title())