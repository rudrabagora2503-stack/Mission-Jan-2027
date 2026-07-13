import pandas as pd
from  Modules.categorised_transactions import food_total_expense,transport_total_expense,utilities_total_expense,health_total_expense,rent_total_expense,entertainment_total_expense,shopping_total_expense
from Modules.load import loader


#---------------------------expense summary--------------------------------------------------

def total_expense_each_cat():
    total_cat_list=[]
    food=food_total_expense()
    transport=transport_total_expense()
    utilities=utilities_total_expense()
    health=health_total_expense()
    rent=rent_total_expense()
    entertainment=entertainment_total_expense()
    shopping=shopping_total_expense()
    total_cat_list.extend([food,transport,utilities,health,rent,entertainment,shopping])
    return total_cat_list


def total_expense():
    all_expenses=total_expense_each_cat()
    return sum(all_expenses)



def percentages():
    per_dict={}
    rent=rent_total_expense()
    rent_per=(rent/total_expense())*100
    per_dict['Rent']=float(round(rent_per))
    
    food=food_total_expense()
    food_per=(food/total_expense())*100
    per_dict['Food']=float(round(food_per))
    
    utility=utilities_total_expense()
    utility_per=(utility/total_expense())*100
    per_dict['Utilities']=float(round(utility_per))
    
    transport=transport_total_expense()
    transport_per=(transport/total_expense())*100
    per_dict['Tranport']=float(round(transport_per))

    entertainment=entertainment_total_expense()
    entertainment_per=(entertainment/total_expense())*100
    per_dict["Entertainment"]=float(round(entertainment_per))
    
    health=health_total_expense()
    health_per=(health/total_expense())*100
    per_dict['Health']=float(round(health_per))

    shopping=shopping_total_expense()
    shopping_per=(shopping/total_expense())*100
    per_dict['Shopping']=float(round(shopping_per))
    return per_dict




def avg_overall_expense():
    total=total_expense()
    dt=loader()
    all_row=[]
    for i in range(len(dt)):
        all_row.append(dt.iloc[i])
    avg=total/len(all_row)
    return avg
    



#[--------------------------------------categorical analysis]--------------------------------------------------



def highest_sepending_category():
    
    expenses=total_expense_each_cat()
    highest_ex=int(max(expenses))
    percentage_d=percentages()
    if highest_ex==food_total_expense():
        return f"highest spending category:Food= {highest_ex}, {percentage_d['Food']}% of total Expense.\n\n"
    elif highest_ex==transport_total_expense():
        return f"highest spending category:Transport= {highest_ex}, {percentage_d['Transport']}% of total Expense.\n\n"
    elif highest_ex==rent_total_expense():
        return f"highest spending category:Rent= {highest_ex}, {percentage_d['Rent']}% of total Expense.\n\n"
    elif highest_ex==entertainment_total_expense():
        return f"highest spending category:Entertainment= {highest_ex}, {percentage_d['Entertainment']}% of total Expense.\n\n"
    elif highest_ex==utilities_total_expense():
        return f"highest spending category:Utilities= {highest_ex}, {percentage_d['Utilities']}% of total Expense.\n\n"
    elif highest_ex==health_total_expense():
        return f"highest spending category:Health= {highest_ex}, {percentage_d['Health']}% of total Expense.\n\n"
    elif highest_ex==shopping_total_expense():
        return f"highest spending category:Shopping= {highest_ex}, {percentage_d['Shopping']}% of total Expense.\n\n"






#-------------------------------------payment analysis--------------------------------------


def most_used_medium():
    cash=[]
    card=[]
    online=[]
    dt=loader()
    all_row=[]
    for i in range(len(dt)):
        all_row.append(dt.iloc[i])
        if all_row[i]['Payment_Mode']=='Card':
            card.append(all_row[i])
        elif all_row[i]['Payment_Mode']=='Online':
            online.append(all_row[i])
        else:
            cash.append(all_row[i])
    if len(card)>len(cash) and len(card)>len(online):
        return 'Card'
    elif len(cash)>len(card) and len(cash)>len(online):
        return 'Cash'
    else:
        return 'Online'

    







