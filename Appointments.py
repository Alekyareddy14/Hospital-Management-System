import Patients
import Doctors
import Departments

appointments=[]
def appointment_menu():
    while True:
        print('-----appointment menu----')
        print('1.add appointment')
        print('2.view  appointment')
        print('3.search appointment')
        print('4.update appointmet')
        print('5.delete appointment')
        print('6.back to menu')
        try:
            choice=int(input('enter your choice:'))
        except ValueError:
            print('please enter valid choice')
            continue
        if choice==1:
            add_appointment()
        elif choice==2:
            view_appointment()
        elif choice==3:
            search_appointment()
        elif choice==4:
            update_appointment()
        elif choice==5:
            delete_appointment()
        elif choice==6:
            break
        else:
            print('invalid choice')
    
    
    
    
def add_appointment():
    try:
        appointment_id=len(appointments)+1
        patient_id=int(input('enter patientid:'))
        doc_id=int(input('enter doc id:'))
        department_id=int(input('enter departmentid:'))
        appointment_date=input('enter  appointment date (DD-MM-YYYY):')
        appointment_time=input('enter appointment time (HH:MM,AM/PM)')
        reason_for_visit=input('enter reason for  visit:')
        patient_found=False
        doctor_found=False
        department_found=False
        for i in Patients.patients:
            if i['Patient_id']==patient_id:
                print('patient found')
                patient_found=True
                break
        else:
            print('patient not found')
        for i in Doctors.doctors:
            if i['Doc_id']==doc_id:
                print('doctor found')
                doctor_found=True
                break
        else:
            print('doctor not found')
        for i in Departments.departments:
            if i['Depart_id']==department_id:
                print('department found')
                department_found=True
                break
        else:
            print('department not found')
        if patient_found and doctor_found and department_found:
            print('all verified ,you can book appointment:')
        if not (patient_found and doctor_found and department_found):
            print('appointment booking failed')
            return
        doctor_department_match = False
        for  i in  Doctors.doctors:
            if i['Doc_id']==doc_id:
                for j in Departments.departments:
                    if  j['Depart_id']==department_id:
                        if i['Department']==j['Name']:
                            doctor_department_match=True
                            print('doctor department matched')
                            break
                if doctor_department_match:
                    break
        if not doctor_department_match:
            print('doctor department not matched')
        if patient_found and doctor_found  and department_found and doctor_department_match:
            print('all verified, you  can book appointment')
        else:
            print('please enter valid  details  to  continue')
        if not doctor_department_match:
            print('appointment booking failed')
            return
        doctor_available=False
        from datetime import datetime
        date=datetime.strptime(appointment_date,'%d-%m-%Y')
        day=date.strftime('%A')
        print(day)
        for i in Doctors.doctors:
            if  i['Doc_id']==doc_id:
                if  day  in  i['Availability']:
                    doctor_available=True
                    print('doctor is available')
                    break
                else:
                    print('doctor is not available')
                    break
        duplicate_appointment=False
        if doctor_available:
            for  i in  appointments:
                if (i['Doc_id']==doc_id and i['Appointment_date']==appointment_date and i['Appointment_time']==appointment_time):
                    duplicate_appointment=True
                    print('appointment slot already booked')
                    break
        if (patient_found and doctor_found and department_found
            and doctor_department_match and doctor_available
            and not duplicate_appointment):
            appointment={
                'Appointment_id':appointment_id,
                'Patient_id':patient_id,
                'Doc_id':doc_id,
                'Department_id':department_id,
                'Appointment_date':appointment_date,
                'Appointment_time':appointment_time,
                'Reason_for_visit':reason_for_visit
            }
            appointments.append(appointment)
            print(appointments)
        else:
            print('appointment booking failed')
    except ValueError:
        print('please enter valid details')


#
def  view_appointment():
    if not appointments:
      print('no appointments found')
    else:
        for i in appointments:
            print('appointment details:',i)

  
def search_appointment():
    try:
        search_appointment_id=int(input('enter appointment id:'))
        for i in appointments:
            if i['Appointment_id']==search_appointment_id:
                print('appointmentdetails:',i)
                break
        else:
            print('appointment not found')
    except ValueError:
        print('please enter valid details')



#
def update_appointment():
    try:
        appointment_id=int(input('enter appointment to update:'))
        for i in appointments:
            if i['Appointment_id']==appointment_id:
                print('1.Appointment_date')
                print('2.Appointment_time')
                print('3.Reason for visit')
                choice=int(input('enter choice to update:'))
                if choice==1:
                    new_appointment_date=input('enter new date:')
                    i['Appointment_date']=new_appointment_date
                elif choice==2:
                    new_appointment_time=input('enter new time:')
                    i['Appointment_time']=new_appointment_time
                elif choice==3:
                    new_reason=input('enter new reason:')
                    i['Reason_for_visit']=new_reason
                else:
                    print('invalid choice')
                    break
                if choice in[1,2,3]:
                    print('sucessfully updated')
                    print(i)
                    break
        else:
            print('please enter valid appointment details')
    except ValueError:
        print('please enter valid details')


#
def  delete_appointment():
    try:
        appointment_id=int(input('enter appointmentid:'))
        for  i in appointments:
            if i['Appointment_id']==appointment_id:
                conformation=input('do you want to  delete?(yes/no)')
                if conformation.lower()=='yes':
                    appointments.remove(i)
                    print('Remaining appointments:',appointments)
                    print('sucessfully deleted')
                    break
                else:
                    print('deletion cancelled')
                    break
        else:
            print('Appointment not found')
    except ValueError:
        print('please enter valid details')



