import json
from datetime import date , datetime
from pathlib import Path
import sys
import argparse

file_path = Path("db.json")
parser = argparse.ArgumentParser(description="Expense Tracker")
subparsers=parser.add_subparsers(dest="command",help="sub command help")
add_parser=subparsers.add_parser("add")
add_parser.add_argument("--description",help="Description of the expense",required=True)
add_parser.add_argument("--amount",help="Amount of the expense",required=True)
show_parser=subparsers.add_parser("show",help="show all expenses")
summary_parser=subparsers.add_parser("summary")
delete_parser=subparsers.add_parser("delete")
delete_parser.add_argument("--id",help="id of expense to delete",required=True)

def add_expense(description,amount) :

    expenses = []

    try :
        with open(file_path,"r",encoding="utf-8") as file:
            expenses = json.load(file)

    except FileNotFoundError:
        print("File not found. Creating a new file.")
        with open(file_path,"w",encoding="utf-8") as file:
            json.dump([],file)

    id=1

    for expense in expenses: 
        if (expense["id"]==id): id+=1

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try :
        if (amount<0) :
            raise ValueError("Amount cannot be negative.")

    except ValueError as e:
        print(f"Error adding expense: {e}")
        return

    expense = {
        "id" : id,
        "description" : description,
        "amount" : amount,
        "date" : now_str
    }

    expenses.append(expense)
    with open(file_path,"w",encoding="utf-8") as file:
        json.dump(expenses,file,indent=4)
    

    return f"{expense} added successfully."

def get_expenses() :
    expenses = []
    try :
        with open(file_path,"r",encoding="utf-8") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        print("File not found. Creating a new file.")
        with open(file_path,"w",encoding="utf-8") as file:
            json.dump([],file)

    for expense in expenses :
        print(f"ID: {expense['id']}, Description: {expense['description']}, Amount: {expense['amount']}, Date: {expense['date']}\n")
    
def summary():
    expenses=[]
    try :
        with open(file_path,"r",encoding="utf-8") as file :
            expenses = json.load(file)
    except FileNotFoundError :
        print("No file found No summary exist")

    sum=0
    for expense in expenses :
        sum+=expense["amount"]
    
    print(f"Total expenses Till date amount:- {sum}") 

def delete(id):
    expenses = []
    try : 
        with open(file_path,"r",encoding="utf-8") as file:
            expenses=json.load(file)
    except FileNotFoundError :
        print("No file Found")
        return
    new_expense=[]
    for expense in expenses :
        if (expense["id"]!=id) :
            new_expense.append(expense)
    
    i=1
    for expense in new_expense :
        expense["id"]=i
        i+=1
    
    try :
        with open(file_path,"w",encoding="utf-8") as file :
            json.dump(new_expense,file,indent=4)
    except FileNotFoundError : 
        print("No file Found")
        return


if __name__ == "__main__":
    args=parser.parse_args()
    if (args.command=="add") :
        try :
            description = args.description
            amount = float(args.amount)
            if (amount < 0) : 
                raise ValueError("Amount cannot be negative.")
            result = add_expense(description,amount)
            print(result)
        except ValueError as e:
            print(f"Error adding expense: {e}")
    elif (args.command=="show") :
        get_expenses()
    
    elif (args.command=="summary") :
        summary()

    elif (args.command=="delete") :
        try :
            id = int(args.id)
            if (id<0) : 
                raise ValueError("Id cannot be negative")
            delete(id)
        except ValueError as e:
            print(f"Error : {e}")


    

    





