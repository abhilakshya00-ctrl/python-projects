a = int(input("Enter yout income: "))
class Expense_Tracker:
    income = a
    savings = 20 #20% of income goes to savings
    fun_money = 20 #20% of income goes to fun money to spend on whatever you want
    grocery = 30 #30% of income goes to grocery 
    emergency_fund = 30 #30% of income goes to emergency fund

    @property
    def incomeAfterSavings(self):
        return (self.income*(self.savings/100))
    @incomeAfterSavings.setter
    def incomeAfterSavings(self, savings):
        self.savings = (savings/self.income)*100


    @property
    def incomeAfterGrocery(self):
        return (self.income*(self.grocery/100))
        
    @incomeAfterGrocery.setter
    def incomeAfterGrocery(self, grocery):
        self.grocery = (grocery/self.income)*100

        
    @property
    def incomeAfterFun_money(self):
        return (self.income*(self.fun_money/100))
    
    @incomeAfterFun_money.setter
    def incomeAfterFun_money(self, fun_money):
        self.fun_money = (fun_money/self.income)*100
        
    @property
    def incomeAfterEmergency_fund(self):
        return (self.income*(self.emergency_fund/100))
    @incomeAfterEmergency_fund.setter
    def incomeAfterEmergency_fund(self, emergency_fund):
        self.emergency_fund = (emergency_fund/self.income)*100

e = Expense_Tracker()
        
with open("expense_tracker.txt", "a") as f:
    f.write("New budgets ngas\n")
    f.write(f"Savings are {e.incomeAfterSavings}\n")        
    f.write(f"Fun Money for this month is {e.incomeAfterFun_money}\n")        
    f.write(f"Grocery budget is {e.incomeAfterGrocery}\n")        
    f.write(f"Emergency fund for this month is {e.incomeAfterEmergency_fund}\n")        
    


        
# print(f"Savings are {e.incomeAfterSavings}")
# print(f"Fun Money for this month is {e.incomeAfterFun_money}")
# print(f"Grocery budget is {e.incomeAfterGrocery}")
# print(f"Emergency fund for this month is {e.incomeAfterEmergency_fund}")
    # def __init__(self,income, grocery, savings, emergency_fund):
    #     self.income = income
    #     self.grocery = grocery
    #     self.savings = savings
    #     self.emergency_fund = emergency_fund
# print(f"Money left after savings is {e.incomeAfterSavings}")