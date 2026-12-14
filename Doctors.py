doctors=[]
def doctor_menu():
    while True:
        print('-----doctor menu----')
        print('1.add doctor')
        print('2.view  doctor')
        print('3.search doctor')
        print('4.update doctor')
        print('5.delete doctor')
        print('6.back to menu')
        try:
            choice=int(input('enter your choice:'))
        except ValueError:
            print('please enter valid choice')
            continue
        if choice==1:
            add_doc()
        elif choice==2:
            view_doc()
        elif choice==3:
            search_doctor()
        elif choice==4:
            update_doctor()
        elif choice==5:
            delete_doctor()
        elif choice==6:
            break
        else:
            print('invalid choice')



def add_doc():
    try:
        doc_id=len(doctors)+1
        name=input('enter doctor name:')
        age=int(input('enter doctor age:'))
        gender=input('enter doctor gender:')
        specialization=input('enter  doctor specialization:')
        phone_number=input('enter doctor phone number:')
        consultation_fee=int(input('enter fee:'))
        department=input('enter doctor department:')
        availability=input('enter doctor availability:')
        doctor={
            'Doc_id':doc_id,
            'Name':name,
            'Age':age,
            'Gender':gender,
            'Specialization':specialization,
            'Phone number':phone_number,
            'Consultation fee':consultation_fee,
            'Department':department,
            'Availability':availability
        }
        doctors.append(doctor)
        print(doctors)
    except ValueError:
        print('please enter valid details')


#
def  view_doc():
    if not doctors:
        print('doctor not found')
    else:
        for i in doctors:
            print('doctor details:',i)

  
  
def search_doctor():
    try:
        search_doc_id=int(input('enter doc_id to search:'))
        for i in doctors:
            if i['Doc_id']==search_doc_id:
                print('doctor details:',i)
                break
        else:
            print('doctor not found')
    except  ValueError:
        print('please enter valid details')



#
def update_doctor():
    try:
        doc_id=int(input('enter doc_id that needs update:'))
        for i in doctors:
            if i['Doc_id']==doc_id:
                print('1.Name')
                print('2.Age')
                print('3.Gender')
                print('4.Specialization')
                print('5.phone number')
                print('6.Consultation fee')
                print('7.Department')
                print('8.Availability')
                choice=int(input('enter choice to update:'))
                if choice==1:
                    new_name=input('enter new name:')
                    i['Name']=new_name
                elif choice==2:
                    new_age=int(input('enter new age:'))
                    i['Age']=new_age
                elif choice==3:
                    new_gender=input('enter new gender:')
                    i['Gender']=new_gender
                elif choice==4:
                    new_specialization=input('enter new specialization:')
                    i['Specialization']=new_specialization
                elif choice==5:
                    new_phone_number=input('enter new phone number:')
                    i['Phone number']=new_phone_number
                elif choice==6:
                    new_consultation_fee=int(input('enter new consulation fee:'))
                    i['Consultation fee']=new_consultation_fee
                elif choice==7:
                    new_department=input('enter new department:')
                    i['Department']=new_department
                elif choice==8:
                    new_availability=input('enter new availability:')
                    i['Availability']=new_availability
                else:
                    print('invalid choice')
                    break
                if choice in[1,2,3,4,5,6,7,8]:
                    print('sucessfully updated')
                    print(i)
                    break
        else:
            print('please enter valid doc_id')
    except ValueError:
        print('please enter valid details')




#
def delete_doctor():
    try:
        doc_id=int(input('enter doc id to delete'))
        for  i in doctors:
            if i['Doc_id']==doc_id:
                conformation=input('do you want to delete?(yes/no)')
                if conformation.lower()=='yes':
                    doctors.remove(i)
                    print('Remaining doctors:',doctors)
                    print('sucessfully deleted')
                    break
                else:
                    print('deletion cancelled')
                    break
        else:
            print('please enter valid doctor id')
    except ValueError:
        print('please enter valid details')
  


#

  