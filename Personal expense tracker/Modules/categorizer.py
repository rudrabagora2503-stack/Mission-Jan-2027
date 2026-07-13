from Modules.load import loader                 #trans , rent ,health,entertainment, utilities,food,

def transports():
    
    transport=[]
    dt=loader()
    for i in range(len(dt)):
        row=dt.iloc[i]
        if row['Category']=='Transport':
            transport.append(row)
    return transport

def entertainments():
    dt=loader()
    entertainment=[]
    for i in range(len(dt)):
        row=dt.iloc[i]
        if row['Category']=='Entertainment':
            entertainment.append(row)

    return entertainment


def foods():
    
    dt=loader()
    food=[]

    for i in range(len(dt)):
        row=dt.iloc[i]
        if row['Category']=='Food':
            food.append(row)
    return food

def utilitiess():
    utilities=[]
    dt=loader()
    for i in range(len(dt)):
        row=dt.iloc[i]
        if row['Category']=='Utilities':
            utilities.append(row)
    return utilities




    
def rents():
    rent=[]
    dt=loader()
    for i in range(len(dt)):
        row=dt.iloc[i]
        if row['Category']=='Rent':
            rent.append(row)  
    return rent


def healths():
    health=[]
    dt=loader()
    for i in range(len(dt)):
        row=dt.iloc[i]
        if row['Category']=='Health':
            health.append(row)
    return health

def shoppings():
    shopping=[]
    dt=loader()
    for i in range(len(dt)):
        row=dt.iloc[i]
        if row['Category']=='Shopping':
            shopping.append(row)
    return shopping


    



















