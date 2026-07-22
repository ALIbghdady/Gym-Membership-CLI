import time
import os

print("\nwelcame to Gym mimpershipe ")
# دالة المسح
def clear ( ) :
    os.system("clear")
    
#الكلاس
class Member :
    def __init__(self,name_1,name_2,id,status):
        
        self.first_name = name_1
        self.last_name = name_2
        self.ID = id
        self.status = status
        
# قاموس الاعضاء          
members = {}

#اللوب الدائم
while True :
    clear ( )
    
    print("""
choose an action :
    
    1.  Add new nember
    2.  Display all member
    3.  search for a member
    4.  Exite  """)
    
    ch_use = input ("\n    choos ( 1---> 4 ) :")

#اذا كان الإختيار 1        
    if ch_use == "1" :
        
        time.sleep(1)
        clear ( )
        a = input("Enter the first name : ")
        b = input("Enter the last name : ")
        c = input("Enter the ID : ")
        d = input("Enter the status (active , anactive ) or click enter : ")
        if d == "active" :
            status = "active"
        else:
            status = "anactive"
            
        members[a] = Member (a,b,c,status)
        print("\n member added secsesfoly")
        time.sleep(2)
        
#إذا كان الإختيار 2        
    elif ch_use == "2" :
            
            print("\n\nLoading ....")
            time.sleep(1.5)
            clear ( )
            
            for key in members :
                user = members[key]
                print(f"""
first name : {user.first_name}
last name : {user.last_name}
ID : {user.ID}
status : {user.status}
________________  """)

            print(f"\nnumper of members in the GYM :  {  len(members)  }")
            input("\nclick enter to exit : ")
            
            
            
          
#اذا كان الإختيار 3
    elif ch_use == "3" :
        time.sleep(1)
        clear ( )
        print("""
search by : 
  1. first name
  2. ID
  3. status """)

        choice = input("Enter the method : ")   
        
        
        #البحث بالاسم
        if choice == "1" :
            a = input("\nEnter the first name : ")
            for key in members :
                if  key == a :
                    user = members[key]
                    print(" ")
                    print(f"""
first name : {user.first_name}
last name : {user.last_name}
ID : {user.ID}
status : {user.status}
___________ """)
                input("\n click enter to exit")
                    
                        
          #البحث بالآي دي
        elif choice == "2" :
            a = input("\nEnter the ID : ")  
                
            for key in members :
                user = members[key]
                if user.ID == a :
                    print(f"""
first name : {user.first_name}
last name : {user.last_name}
ID : {user.ID}
status : {user.status}
___________ """)
         
                input("\n click enter to exit")
        
                                                            
        #البحث حسب الحالة
        elif choice == "3" :
            a = input("\nenter the status (active , anactive ) :") 
            
            for key in members :
                user = members[key]
                if user.status == a :  
                    print(f"""
first name : {user.first_name}
last name : {user.last_name}
ID : {user.ID}
status : {user.status}
___________ """)
                input("\n click enter to exit")        
                                  
        #اذا كان إختيار خارجي للبحث
        else:
            print("rapite again ")            
            time.sleep(3)
            
      
   #خيار الخروج             
    elif ch_use == "4" :
        print("\nExiting .......")
        time.sleep(2) 
        clear( )
        break 
                                                                          
    #اذا اختار شيئ غير الأربعة                                    
    else:
        print("rapite again")   
        time.sleep(3)                 
            
        
        
        