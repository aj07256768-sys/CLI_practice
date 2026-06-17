import argparse 
from storage import Data_base 
from models import Expense,Income 

def menu():
    db=Data_base("data/db.json") 

    parser=argparse.ArgumentParser(description="cli commandline interface")
    subcommand=parser.add_subparsers(dest="command",required=True)

    # expense command
    Expense_parser = subcommand.add_parser("expense" ,help="add an expense")
    Expense_parser.add_argument("-a","--amount",required=True,type=float,help="add an amount (e.g 50$,)")
    Expense_parser.add_argument("-c","--category",required=True,type=str,help="add an category (e.g food,leisure)")

    #income command
    
    Income_parser = subcommand.add_parser("income",help="add an income")
    Income_parser.add_argument("-a","--amount",type=float,required=True,help="add an amount(80$)")
    Income_parser.add_argument("-c","--category",type=str,required=True,help="add an category(salary,wage)")

    # view commands 
    view_parser = subcommand.add_parser("view" ,help="view history")
    

    # deleting 
    delete_parser = subcommand.add_parser("delete" ,help="remove a data")
    delete_parser.add_argument("-i","--index",type=int,required=True,help="remove using an intger")

   # updating 

    update_parser = subcommand.add_parser("update",help="update")
    update_parser.add_argument("-i","--index",type=int,required=True,help="update using an intger")

    update_parser.add_argument("-a","--amount",type=float,help="add an amount(80$)")
    update_parser.add_argument("-c","--category",type=str,help="add an category(salary,wage)")
    update_parser.add_argument("-t","--type",type=str,help="add an category(salary,wage)")








    # variable to keep the arguments from the commandline b4 we store them in the db.json 
    args=parser.parse_args() 

    # logics 
    if args.command=="expense":
        Current_data=Expense(args.amount,args.category)
        db.Append_data(Current_data.To_dict()) 

    elif args.command == "income":
        Current_data= Income(args.amount,args.category)
        db.Append_data(Current_data.To_dict()) 


    elif args.command == "view":
        Current_data=db.Load_data()

        T_income= 0.0 
        T_expense= 0.0

        for item in Current_data:
            if item.get("type")== "income":
                T_income +=item["amount"]

            elif item.get("type")=="expense":
                T_expense +=item["amount"] 

        balance = T_income - T_expense 
        if not Current_data:
            print(f"balance:{balance:.2f}") 

        else:
            print(f'T_income:{T_income:.2f}') 
            print(f'T_expense:{T_expense:.2f}')
            print(f'Balance:{balance:.2f}')    
    
   






    elif args.command == "delete":
        db.deleted(args.index)   


    elif args.command=="update":
        db.update(args.index,args.amount,args.category,args.type)
        


        
            
          

        
       

    



        
        
        
  





        
    

            
    
          






if __name__=="__main__":
    menu()    


        


