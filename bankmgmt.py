import json
import random
import string
from pathlib import Path



class Bank:


    database = 'data.json' # database file
    data = [] # save data as a list / dummy data


    try:
            if Path(database).exists():
                with open(database) as fs:
                    data = json.loads(fs.read()) # load data from database file.
            else:
                 print("no such file exists.")
    except Exception as err:
            print("Error", err)


    # @staticmethod
    # def __update():
    #      with open(Bank.database, 'w') as fs:
    #           fs.write(json.dumps(Bank.data))


    
    @classmethod
    def __update(cls):
         with open(cls.database, 'w') as fs:
              fs.write(json.dumps(Bank.data))

    @classmethod

    def __accountgenerate(cls):
         alpha = random.choices(string.ascii_letters, k=3) # generate 3 random letters
         num = random.choices(string.digits, k=3) # generate 3 random digits
         spchar = random.choices("!@#$%^&*", k=1)

         id = alpha + num + spchar
         random.shuffle(id)
         return "".join(id) # join the list to form a string 


    def createaccount(self): 
        info = {
             "name": input("Enter your name: "),
             "age": int(input("Enter your age: ")),
             "email": input("Enter your email: " ),
             "pin": int(input("Enter your pin: ")),
             "accountNo.": Bank.__accountgenerate(),
             "balance":0
        }
        if info['age']<18 or len(str(info['pin'])) != 4:
             print("Sorry u cannot create an account.")

        else: 
             print("Account created successfully.")
             for i in info:
                  print(f"{i}: {info[i]}") # i-> key, info[i] -> value

             print("please note down your account number for future reference.   ")

             Bank.data.append(info) # add info to data list
             Bank.__update() 


    def depositmoney(self):
         accnumber = input("Enter your account number: ")
         pin = int(input("Enter your pin: "))
         
         userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

         if userdata == False:
              print("Sorry no data found.")
         else:
            amount = int(input("Enter the amount to deposit: "))

            if amount >10000 and amount<0:
                 print("Sorry the amount is too high or too low, youc can add between 0 to 10000.")

            else:
                #  print(userdata)
                 userdata[0]['balance'] += amount; # [0] -> first element of the list, 'balance' -> key, += amount -> add the amount to the balance
                 Bank.__update()
                 print("Amount deposited successfully. Your new balance is: ", userdata[0]['balance'])


    def withdrawmoney(self):
         accnumber = input("Enter your account number: ")
         pin = int(input("Enter your pin: "))
         
         userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

         if userdata == False:
              print("Sorry no data found.")
         else:
            amount = int(input("Enter the amount to withdraw: "))

            if userdata[0]['balance'] < amount:
                    print("Sorry insufficient balance.")

        

            else:
                #  print(userdata)
                 userdata[0]['balance'] -= amount; # [0] -> first element of the list, 'balance' -> key, += amount -> add the amount to the balance
                 Bank.__update()
                 print("Amount withdrawn successfully. Your new balance is: ", userdata[0]['balance'])
        


    def showdetails(self):
         accnumber = input("Enter your account number: ")
         pin = int(input("Enter your pin: "))

         userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
         print("Your information are \n\n\n ")

         for i in userdata[0]: # userdata[0] -> first element of the list, i -> key
              print(f"{i}:{userdata[0][i]}") # i-> key, userdata[0][i] -> value



    def updatedetails(self):
         accnumber = input("Enter your account number: ")
         pin = int(input("Enter your pin: "))
         
         userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

         if userdata == False:
              print("Sorry no data found.")
         else:
              print(" You cannot change the age, account number and balance.")

              print("Fill the details for change or leave it empty if no change")

              newdata ={
                   "name": input("Enter yor name or press enter to skip: "),
                   "email": input("Enter your email or press enter to skip: "),
                   "pin": input("Enter your pin or press enter to skip: ")
                   }
              if newdata["name"] == "": 
                   newdata["name"] = userdata[0]['name'] # if the user does not want to change the name, then the old name will be assigned to the new name.
              if newdata["email"] == "":
                   newdata["email"] = userdata[0]['email']
              if newdata["pin"] == "":
                   newdata["pin"] = userdata[0]['pin']

              newdata['accountNo.'] = userdata[0]['accountNo.']
              newdata['age'] = userdata[0]['age']
              newdata['balance'] = userdata[0]['balance']

              if type(newdata['pin']) == str:
                   newdata['pin'] = int(newdata['pin'])

              for i in newdata:
                   if newdata[i] == userdata[0][i]:
                        continue
                   else:
                        userdata[0][i] = newdata[i]

              Bank.__update()
              print("Details updated successfully.")



    def deleteaccount(self):
        accnumber = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
         
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
                print("Sorry no data found.")
        else:
             check = input("Press y to delete your account: ")

             if check == 'n' or check == 'N':
                  print("Bypassed")
             else:
                  index = Bank.data.index(userdata[0]) # index() method is used to find the index of the element in the list. It returns the index of the first occurrence of the element in the list. If the element is not found, it raises a ValueError.
                  Bank.data.pop(index) 
                  print("Account deleted successfully.")
                  Bank.__update()




user = Bank()  # object of class Bank
print("press 1 for creating an account")
print("press 2 for depositing the money")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating details")
print("press 6 for deleting the account")

check = int(input("Enter your choice: "))

if check == 1:
    user.createaccount()

if check == 2:
    user.depositmoney()

if check == 3:
    user.withdrawmoney()

if check == 4:
     user.showdetails()

if check == 5:
     user.updatedetails()

if check == 6:
     user.deleteaccount()
