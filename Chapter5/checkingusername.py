current_users=["admin","ronaldo","messi","neymar","mbappe"]
new_users=["ronaldo","neymar","haaland","kane","modric"]
for user in new_users:
    user.lower()
    if user in current_users:
        print(f"{user} is already taken.")
    else:
        print(f"{user.title()} is available.")
