favorite_languages={
    'jen':'python',
    'sarah':'c',
    'edward':'ruby',
    'phil':'python'
}
# People who should poll
list_poll=['jen','sarah','edward','phil','randy','brock']
# Loop for list of people 
for i in list_poll:
    if i in favorite_languages:
        print(f"{i.title()}, We thank you for your vote")
    else:
        print(f"{i.title()},Please go ahead and cast your vote")
