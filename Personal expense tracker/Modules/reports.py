import pandas
from Modules.load import loader
from Modules.visualise import pie_show
from Modules.analyser import highest_sepending_category, total_expense, avg_overall_expense, most_used_medium,percentages
from Modules.categorised_transactions import highest_spending_record


def insights():
    per=percentages()
    total_ex=total_expense()
    avg_exp=avg_overall_expense()
    media=most_used_medium()
    highest_record=highest_spending_record()
    highest_spending_category_insight=highest_sepending_category()
    dt=loader()

    no_trans_insights=f"You made {len(dt)} transactions.\n"
    total_ex_insight=f"the total expense is: {total_ex}.\n"
    avg_exp_insight=f"on an average the spendings were around: {avg_exp}.\n"
    media_insight=f"the most used payment method was: {media}.\n"
    
    insights_l=[]
    insights_l.extend([no_trans_insights,total_ex_insight,avg_exp_insight,media_insight,highest_spending_category_insight])
    return insights_l












