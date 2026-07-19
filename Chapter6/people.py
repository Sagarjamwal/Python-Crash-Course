person1={"first_name":"sagar","last_name":"Jamwal","Age":24,"City":"Shimla"}
person2={"first_name":"Jack","last_name":"Stauber","Age":28,"City":"Pittsburgh"}
person3={'first_name':'Brock','last_name':'Lesnar','Age':49,'City':'Minneapolis'}
people={'sj':
        {
          "first_name":"sagar","last_name":"Jamwal","Age":24,"City":"Shimla"  
        },
        'js':
        {
            "first_name":"Jack","last_name":"Stauber","Age":28,"City":"Pittsburgh"
        },
        'bl':
        {
            'first_name':'Brock','last_name':'Lesnar','Age':49,'City':'Minneapolis'
        }
        }
for name,info in people.items():
    print("Username is :"+name)
    fullname=info['first_name']+""+info['last_name']
    location=info['City']
    print("Full name is "+fullname.title())
    print("Location is "+location.title())

    

