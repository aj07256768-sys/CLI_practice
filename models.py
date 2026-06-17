class Transaction: 
    def __init__(self,amount:float,category:str):
        self.amount= amount 
        self.category=category 



    def To_dict(self): 
        return{
            "amount":self.amount,
            "category":self.category,
            "type":getattr(self,"type","unknown")

        }

class Expense(Transaction):
    def __init__(self,amount,category): 
        super().__init__(amount,category)
        self.type="expense" 

class Income(Transaction):
    def __init__(self,amount,category): 
        super().__init__(amount,category)
        self.type="income"      





