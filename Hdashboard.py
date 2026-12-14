import  Patients
import  Doctors
import Departments
import Appointments
import Pharmacy
import Records
import Bills

def h_dashboard():
    while True:
        print('-----hospital dashoard menu-----')
        print('1.hospital dashboard')
        print('2.back to menu')
        try:
            choice=int(input('enter your choice:'))
        except ValueError:
            print('please enter valid details')
            continue
        if choice==1:
            hospital_dashboard()
        elif choice==2:
            break
        else:
            print('invalid choice')





def hospital_dashboard():
    print('------HOSPITAL  MANAGEMENT--------')
    print('total_patients:',len(Patients.patients))
    print('total_doctors:',len(Doctors.doctors))
    print('total departments:',len(Departments.departments))
    print('total_appointments:',len(Appointments.appointments))
    print('total_medicines:',len(Pharmacy.medicines))
    print('total_purchases:',len(Pharmacy.purchases))
    print('medical_records:',len(Records.medical_records))
    print('total_bills:',len(Bills.bills))
    total_revenue=0
    for i in Bills.bills:
        total_revenue+=i['Total_amount']
    print('total revenue:',total_revenue)

#

  