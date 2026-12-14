import Patients
import Doctors
import Appointments
import Pharmacy

bills=[]

def bill_menu():
    while True:
        print('-----bill menu----')
        print('1.generate bill')
        print('2.view bill')
        print('3.back to menu')
        try:
            choice=int(input('enter your choice:'))
        except ValueError:
            print('please valid details ')
            continue
        if choice==1:
            generate_bill()
        elif choice==2:
            view_bills()
        elif choice==3:
            break
        else:
            print('invalid choice')
#

def generate_bill():
    try:
        patient_found=False
        patient_id=int(input('enter patient id:'))
    
        for i in Patients.patients:
            if i['Patient_id']==patient_id:
                patient_found=True
                print('patient found')
                break
    
        if not patient_found:
            print('please enter valid details')
            return
    
        appointment_id=int(input('enter appointment id:'))
        appointment_found=False
    
        for i in Appointments.appointments:
            if i['Appointment_id']==appointment_id and i['Patient_id']==patient_id:
                doc_id=i['Doc_id']
    
                for j in Doctors.doctors:
                    if j['Doc_id']==doc_id:
                        consultation=j['Consultation fee']
                        appointment_found=True
                        print('appointment found')
                        break
                break
    
        if not appointment_found:
            print('please enter valid details')
            return
    
        medicine_charges=0
    
        for i in Pharmacy.purchases:
            if i['Patient_id']==patient_id:
                medicine_charges+=i['Amount']
    
        total_amount=consultation+medicine_charges
    
        bill={
            'Patient_id':patient_id,
            'Appointment_id':appointment_id,
            'Consultation fee':consultation,
            'Medicine_charges':medicine_charges,
            'Total_amount':total_amount
        }
    
        bills.append(bill)
        print('Bill generated successfully')
        print(bill)
    except  ValueError:
        print('please enter valid details')

            

#
def view_bills():
    if not bills:
      print('no bills found')
    else:
        for i in bills:
            print('bills found',i)


#

