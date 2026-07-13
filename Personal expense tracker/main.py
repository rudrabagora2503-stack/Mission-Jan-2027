import pandas as pd
from  Modules.analyser import percentages,highest_sepending_category,avg_overall_expense,most_used_medium,total_expense,total_expense_each_cat
from Modules.reports import insights
from Modules.visualise import pie_show
from Modules.categorised_transactions import highest_spending_record
from Modules.load import loader
from Modules.categorizer import rents,foods,entertainments,healths,transports,shoppings,utilitiess





print("INSIGHTS:")
insight=insights()
for i in insight:
    print(i)

while True:

    print("For viewing DISTRIBUTION of expenses between categories Write 'distribution'.")

    print("For viewing TOTAL EXPENSE IN EACH CATEGORY  Write 'total in each category'.")

    print("For viewing ALL RECORDS of a specific category Write the category name in lowercase.")

    print("For viewing ALL RECORDS Write the 'all records'.")

    cat_list=['food','transport','health','rent','utility','shopping','entertainment']

    ch=input("enter your interest: ")

    if ch=='distribution':
        print(percentages())
        pie_show()


    elif ch=='total in each category':
        total_each_cat=total_expense_each_cat()
        print("Food: ",total_each_cat[0])
        print("Utilities: ",total_each_cat[2])
        print("Transport: ",total_each_cat[1])
        print("Health: ",total_each_cat[3])
        print("Entertainment: ",total_each_cat[5])
        print("Rent: ",total_each_cat[4])
        print("Shopping: ",total_each_cat[6])

    elif ch in cat_list:
        if ch=='transport':
            print(transports())
        elif ch=='rent':
            print(rents())
        elif ch=='food':
            print(foods())
        elif ch=='shopping':
            print(shoppings())
        elif ch=='utilities' or ch=='utility':
            print(utilitiess())
        elif ch=='entertaiment':
            print(entertainments())
        elif ch=='health':
            print(healths())
    elif ch=='all records':
        print(loader())
    else:
        print("Kindly use the commands as directed ! ")
    

    con=input("Want more DATA? (y/n):")
    if con=='y' or con=='Y':
        continue
    else:
        break



    







