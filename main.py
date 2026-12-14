
import Patients
import  Doctors
import Departments
import Appointments
import Pharmacy
import  Records
import Bills
import Hdashboard
def main_menu():
    while True:
      print('-----HOSPITAL MANAGEMENT SYSTEM------')
      print('1.Patients')
      print('2.Doctors')
      print('3.Departments')
      print('4.Appointments')
      print('5.Pharmacy')
      print('6.Medical Records')
      print('7.Bills')
      print('8.Hospital Dashboard')
      print('9.Exit')
      try:
        choice=int(input('Enter your choice:'))
      except ValueError:
        print('please only enter from above choices (numbers only)')
        continue
      if choice==1:
        Patients.patient_menu()
      elif choice==2:
        Doctors.doctor_menu()
      elif choice==3:
        Departments.department_menu()
      elif  choice==4:
        Appointments.appointment_menu()
      elif choice==5:
        Pharmacy.pharmacy_menu()
      elif choice==6:
        Records.record_menu()
      elif choice==7:
        Bills.bill_menu()
      elif choice==8:
        Hdashboard.h_dashboard()
      elif  choice==9:
        print('thank you')
        break
      else:
        print('invalid choice')
main_menu()



