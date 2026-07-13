import matplotlib.pyplot as plt
from  Modules.analyser import percentages

def pie_show():
    per_d=percentages()
    x=list(per_d.keys())
    y=list(per_d.values())
    plt.pie(y,labels=x,autopct='%1.1f') 
    plt.title("Expense  categories:")
    plt.show()


