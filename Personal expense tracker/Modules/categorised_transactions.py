import pandas as pd
from Modules.categorizer import rents,entertainments,foods,transports,utilitiess,healths,shoppings
from Modules.load import loader
def rent_total_expense():
    rent_ex=[]
    ctg_dt=rents()
    for i in range(len(ctg_dt)):
        rent_ex.append(ctg_dt[i]['Amount'])
    total_expense=sum(rent_ex)
    return total_expense

def entertainment_total_expense():
    entertain_ex=[]
    ctg_dt=entertainments()
    for i in range(len(ctg_dt)):
        entertain_ex.append(ctg_dt[i]['Amount'])
    total_expense=sum(entertain_ex)
    return total_expense

def health_total_expense():
    health_ex=[]
    ctg_dt=healths()
    for i in range(len(ctg_dt)):
        health_ex.append(ctg_dt[i]['Amount'])
    total_expense=sum(health_ex)
    return total_expense

def transport_total_expense():
    transport_ex=[]
    ctg_dt=transports()
    for i in range(len(ctg_dt)):
        transport_ex.append(ctg_dt[i]['Amount'])
    total_expense=sum(transport_ex)
    return total_expense

def utilities_total_expense():
    utility_ex=[]
    ctg_dt=utilitiess()
    for i in range(len(ctg_dt)):
        utility_ex.append(ctg_dt[i]['Amount'])
    total_expense=sum(utility_ex)
    return total_expense

def food_total_expense():
    food_ex=[]
    ctg_dt=foods()
    for i in range(len(ctg_dt)):
        food_ex.append(ctg_dt[i]['Amount'])
    total_expense=sum(food_ex)
    return total_expense

def shopping_total_expense():
    shopping_ex=[]
    ctg_dt=shoppings()
    for i in range(len(ctg_dt)):
        shopping_ex.append(ctg_dt[i]['Amount'])
    total_expense=sum(shopping_ex)
    return total_expense

def highest_spending_record():
    dt=loader()
    all_row=[]
    for i in range(len(dt)):
        all_row.append(dt.iloc[i])

    amt=[]
    for b in range(len(dt)):
        amt.append(all_row[b]['Amount'])
    highest_amt=max(amt)

    for j in range(len(dt)):
        if all_row[j]['Amount']==highest_amt:
            highest_spending_record=all_row[j]

            return highest_spending_record
        
        




