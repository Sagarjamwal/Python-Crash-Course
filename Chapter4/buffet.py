foods=("Burger","Pizza","Maggi","Chowmein","French Fries")
for i in foods:
    print(i,end="\t")
# foods[1]="mango" # This will give the intentional error as tuples are immutable
foods=("Burger","Mango Shake","Donut","Chowmein","French Fries")
for i in foods:
    print(i,end="\t")
