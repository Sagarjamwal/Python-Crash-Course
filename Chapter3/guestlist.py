guests=["Alice", "Bob", "Charlie", "David", "Eve" ]
print(f"{guests[0]}, you are invited to the dinner party.")
print(f"{guests[1]}, you are invited to the dinner party.")
print(f"{guests[2]}, you are invited to the dinner party.")
print(f"{guests[3]}, you are invited to the dinner party.")
print(f"{guests[4]}, you are invited to the dinner party.")

#second part of the problem
print(f"\n Unfortunately, {guests[2]} can't make it to the dinner party.")
guests[2]="Anne"
print(f"{guests[0]}, you are invited to the dinner party.")
print(f"{guests[1]}, you are invited to the dinner party.")
print(f"{guests[2]}, you are invited to the dinner party.")
print(f"{guests[3]}, you are invited to the dinner party.")
print(f"{guests[4]}, you are invited to the dinner party.")

#Third part of the problem
print("\n We found a bigger dinner table, so we are inviting 3 more guests.")
guests.insert(0, "Bob M")
guests.insert(2, "Charlie")
guests.append("Taylor")
print(f"{guests[0]}, you are invited to the dinner party.")
print(f"{guests[1]}, you are invited to the dinner party.")
print(f"{guests[2]}, you are invited to the dinner party.")
print(f"{guests[3]}, you are invited to the dinner party.")
print(f"{guests[4]}, you are invited to the dinner party.")
print(f"{guests[5]}, you are invited to the dinner party.")
print(f"{guests[6]}, you are invited to the dinner party.")

# Fourth part of the problem
print("\n Unfortunately, the dinner table wont arrive in time so we can only invite 2 guests")
pop_guest=guests.pop()
print(f"Sorry {pop_guest}, we can't invite you to the dinner party.")
pop_guest=guests.pop()
print(f"Sorry {pop_guest}, we can't invite you to the dinner party.")
pop_guest=guests.pop()
print(f"Sorry {pop_guest}, we can't invite you to the dinner party.")

print(f"\n {guests[0]}, you are still invited to the dinner party.")
print(f"{guests[1]}, you are still invited to the dinner party.")

# Last part of the problem
del guests[1]
del guests[0]
print(guests)