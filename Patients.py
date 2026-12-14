
patients = []
def patient_menu():
    while True:
        print('-----patient menu----')
        print('1.add patient')
        print('2.view  patient')
        print('3.search patient')
        print('4.update patient')
        print('5.delete patient')
        print('6.back to menu')
        try:
            choice=int(input('enter your choice:'))
        except ValueError:
            print('please enter valid choice')
            continue
        if choice==1:
            add_patient()
        elif choice==2:
            view_patient()
        elif choice==3:
            search_patient()
        elif choice==4:
            update_patient()
        elif choice==5:
            delete_patient()
        elif choice==6:
            break
        else:
            print('invalid choice')




def add_patient():
    try:
        patient_id = len(patients)+1
        name = input('Enter patient name: ')
        age = int(input('Enter patient age: '))
        phone_number = input('Enter patient phone number: ')
        address = input('Enter patient address: ')
        gender = input('Enter patient gender: ')
        medical_history = input('Enter patient medical history: ')
    
        patient = {
            'Patient_id': patient_id,
            'Name': name,
            'Age': age,
            'Phone number': phone_number,
            'Address': address,
            'Gender': gender,
            'Medical history': medical_history
        }
    
        patients.append(patient)
        print("Patient registered successfully!")
        print(patients)
    except ValueError:
        print('please enter valid details')
    
#
def  view_patient():
    if not patients:
      print('no patients found')
    else:
        for i in patients:
            print('patients details:',i)

  
def search_patient():
    try:
        search_patient_id=int(input('enter patient_id:'))
        for i in patients:
            if i['Patient_id']==search_patient_id:
                print('patient details :',i)
                break
        else:
          print('patient not found')
    except  ValueError:
        print('please enter valid details')
    
#
def update_patient():
    try:
        patient_id=int(input('enter patient id that needs update:'))
        for i in patients:
            if i['Patient_id']==patient_id:
                print('1.Name')
                print('2.Age')
                print('3.Phone Number')
                print('4.Address')
                print('5.Gender')
                print('6.Medical history')
                choice=int(input('enter choice to update:'))
                if choice==1:
                    new_name=input('enter new name:')
                    i['Name']=new_name
                elif choice==2:
                    new_age=int(input('enter new age:'))
                    i['Age']=new_age
                elif choice==3:
                    new_phone_number=input('enter new phone number:')
                    i['Phone number']=new_phone_number
                elif choice==4:
                    new_address=input('enter new address:')
                    i['Address']=new_address
                elif  choice==5:
                    new_gender=input('enter new gender:')
                    i['Gender']=new_gender
                elif choice==6:
                    new_medical_history=input('enter new medical history:')
                    i['Medical history']=new_medical_history
                else:
                    print('invalid choice')
                    break
                if choice in[1,2,3,4,5,6]:
                    print('suceccfully updated')
                    print(i)
                    break
        else:
          print('please enter valid patient_id')
    except ValueError:
        print('please enter valid details')


#
def delete_patient():
    try:
        patient_id_to_delete=int(input('enter patient id that needs delete:'))
        for i in patients:
            if i['Patient_id']==patient_id_to_delete:
                conformation=input('do you want delete?(yes/no)')
                if conformation.lower()=='yes':
                    patients.remove(i)
                    print('Remaining patients:', patients)
                    print('sucessfully  deleted')
                    break
                else:
                    print('deletion cancelled')
                    break
        else:
            print('patient no found')
    except ValueError:
        print('please enter valid details')
#








