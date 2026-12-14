import Patients
medicines=[]
def pharmacy_menu():
    while True:
        print('-----pharmacy menu----')
        print('1.add medicine')
        print('2.view medicine')
        print('3.search medicine')
        print('4.update medicine')
        print('5.delete medicine')
        print('6.Check medicine')
        print('7.purchase medicine')
        print('8.back to menu')
        try:
            choice=int(input('enter your choice:'))
        except ValueError:
            print('please enter valid choice')
            continue
        if choice==1:
            add_medicine()
        elif choice==2:
            view_medicine()
        elif choice==3:
            search_medicine()
        elif choice==4:
            update_medicine()
        elif choice==5:
            delete_medicine()
        elif  choice==6:
            check_medicine()
        elif choice==7:
            purchase_medicine()
        elif choice==8:
            break
        else:
            print('invalid choice')


def add_medicine():
    try:
        medicine_id=int(input('enter medicine id :'))
        med_name=input('enter medicine name:')
        quantity=int(input('enter quantity:'))
        price=int(input('enter price per unit:'))
        expiry_date=input('enter expiry date(DD-MM-YYYY)')
        medicine={
            'Medicine_id':medicine_id,
            'Med_name':med_name,
            'Quantity':quantity,
            'Price':price,
            'Expiry_date':expiry_date
        }
        medicines.append(medicine)
        print(medicines)
    except ValueError:
        print('please enter valid details')


#
def  view_medicine():
    if  not medicines:
      print('no medicines found')
    else:
        for i in medicines:
            print('medicine details:',i)
  

def search_medicine():
    try:
        search_medicine_id=int(input('enter medicine id:'))
        for i in medicines:
            if i['Medicine_id']==search_medicine_id:
                print('medicine details:',i)
                break
        else:
            print('medicine not found')
    except ValueError:
        print('please enter valid details')
#
def update_medicine():
    try:
        medicine_id=int(input('enter medicine id to update:'))
        for i  in medicines:
            if i['Medicine_id']==medicine_id:
                print('1.Med_name')
                print('2.Quantity')
                print('3.Price')
                print('4.Expiry_date')
                choice=int(input('enter choice to update:'))
                if choice==1:
                    new_name=input('enter new  name:')
                    i['Med_name']=new_name
                elif choice==2:
                    new_quantity=int(input('enter new quantity:'))
                    i['Quantity']=new_quantity
                elif choice==3:
                    new_price=int(input('enter new price:'))
                    i['Price']=new_price
                elif  choice==4:
                    new_expiry_date=input('enter new expiry  date(DD-MM-YYYY)')
                    i['Expiry_date']=new_expiry_date
                else:
                    print('invalid  choice')
                if choice in[1,2,3,4]:
                    print('sucessfully updated')
                    print(i)
                    break
        else:
            print('please enter valid choice')
    except ValueError:
        print('please enter valid details')



#
def  delete_medicine():
    try:
        medicine_id=int(input('enter medicine id to delete:'))
        for i in medicines:
            if i['Medicine_id']==medicine_id:
                conformation=input('do you want to delete?(yes/no)')
                if conformation.lower()=='yes':
                    medicines.remove(i)
                    print('remaining medicines:',medicines)
                    print('sucessfully  deleted')
                    break
                else:
                    print('deletion cancelled')
                    break
        else:
            print('medicine not found')
    except  ValueError:
        print('please enter valid details')



#
def check_medicine():
    try:
        medicine_id=int(input('enter medicine id to check:'))
        for i in medicines:
            if i['Medicine_id']==medicine_id:
                print('medicine availability',i['Quantity'])
                break
        else:
            print('medicine not found')
    except ValueError :
        print('enter valid details')

#

purchases=[]

def purchase_medicine():
    try:
        medicine_id=int(input('enter medicine id to purchase:'))
        patient_id=int(input('Enter patient ID: '))
    
        patient_found=False
        for i in Patients.patients:
            if i['Patient_id']==patient_id:
                patient_found=True
                break
    
        if not patient_found:
            print('patient not found')
            return
    
        for i in medicines:
            if i['Medicine_id']==medicine_id:
                purchase=int(input('enter how units of medicine:'))
    
                if purchase<=0:
                    print('enter valid quantity')
                    return
    
                if i['Quantity']>=purchase:
                    i['Quantity']=i['Quantity']-purchase
                    total=i['Price']*purchase
    
                    print('total price:',total)
                    print('purchase successful')
                    print('remaining quantity:',i['Quantity'])
    
                    purchases.append({
                        'Patient_id':patient_id,
                        'Medicine_id':medicine_id,
                        'Quantity':purchase,
                        'Amount':total
                    })
                else:
                    print('insufficient quantity')
                break
        else:
            print('medicine not found')
    except  ValueError:
        print('enter valid details')



#

  