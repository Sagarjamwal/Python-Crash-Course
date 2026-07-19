cities = {
    'Mumbai': {
        'country': 'India',
        'population': '21.6 million',
        'fact': 'Mumbai is the financial capital of India and houses the Bollywood film industry.'
    },
    'Delhi': {
        'country': 'India',
        'population': '33.8 million',
        'fact': 'Delhi features Khari Baoli, which is Asia\'s largest wholesale spice market.'
    },
    'Shimla': {
        'country': 'India',
        'population': '170,000',
        'fact': 'Shimla served as the official summer capital of British India during colonial rule.'
    }
}
for k,v in cities.items():
    print(f"City name is: {k.title()}")
    print(f"Information about the city: Country is :{v['country'].title()}")
    print(f"Population is :{v['population']}")
    print("Funfact about the city: "+v['fact'])