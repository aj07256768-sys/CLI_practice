import json
import os


class Data_base:

    def __init__(self, file_path):
        self.file_path = file_path
        directory = os.path.dirname(self.file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)

    def write_data(self, data):
        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=3)

    def Load_data(self):
        try:
            with open(self.file_path, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def Append_data(self, Dict):
       Current_data=self.Load_data()

       if not Current_data:
        next_id=0


       else:
        next_id =Current_data[-1]['Id'] +1

       Dict['Id']=next_id

       Current_data.append(Dict) 
       self.write_data(Current_data) 


           

    def update(self,nw_Id,nw_amount,nw_category,nw_type):

        lists = self.Load_data()

        updated = False

        for item in lists:
            if item.get("Id")==nw_Id:
                item["amount"]=nw_amount
                item['category']= nw_category
                item['type']= nw_type 


                updated = True 
                break 

        if updated:
                self.write_data(lists)
                print("well done man ")   
        else:
                print("invalid id")     
    
    def deleted (self,Id):
        load= self.Load_data()

        delete = False

        for item in load:
            if item.get("Id")==Id:
                load.remove(item)
                delete = True
                break
        if delete:
            for index,item in enumerate(load):
                item['Id']=index 
            print('successfully deleted and rearranged')
            self.write_data(load) 
        
          
        else:
            print("invalid invaid index")        





