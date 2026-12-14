import Patients
medical_records=[]
def record_menu():
    while True:
        print('-----medical record menu----')
        print('1.add medical   record')
        print('2.view medical record')
        print('3.search medicalrecord')
        print('4.update medical record')
        print('5.delete medical record')
        print('6.back to menu')
        try:
            choice=int(input('enter your choice:'))
        except ValueError:
            print('please enter valid choice')
            continue
        if choice==1:
            add_medical_record()
        elif choice==2:
            view_medical_record()
        elif choice==3:
            search_record()
        elif choice==4:
            update_record()
        elif choice==5:
            delete_record()
        elif  choice==6:
            break
        else:
            print('invalid choice')



def add_medical_record():
    try:
        patient_id_found=False
        patient_id=int(input('enter patient id:'))
        for i in Patients.patients:
            if i['Patient_id']==patient_id:
                patient_id_found=True
                print('patient_id found')
                break
        else:
            print('patient not found')
        if not patient_id_found:
            print('please enter valid details')
            return
        record_id=len(medical_records)+1
        diagnosis=input('enter diagosis:')
        symptoms=input('enter symptoms:')
        treatment=input('enter treatment:')
        doc_notes=input('enter doctor notes:')
        visit_date=input('enter visit date(DD-MM-YYYY):')
        medical_record={
            'Record_id':record_id,
            'Patient_id':patient_id,
            'Diagnosis':diagnosis,
            'Symptoms':symptoms,
            'Treatment':treatment,
            'Doc_notes':doc_notes,
            'Visit_date':visit_date
        }
        medical_records.append(medical_record)
        print(medical_records)
    except  ValueError:
        print('please enter valid details')



#
def view_medical_record():
    if  not medical_records:
        print('no medical records  found')
    else:
        for i in medical_records:
            print('medical records details:',i)

def search_record():
    try:
        search_record_id=int(input('enter record id:'))
        for i in medical_records:
            if i['Record_id']==search_record_id:
                print('medical details:',i)
                break
        else:
            print('medical record not  found')
    except ValueError:
        print('please enter valid details')

#
def update_record():
    try:
        record_id=int(input('enter record id to update:'))
        for i in medical_records:
            if i['Record_id']==record_id:
                print('1.Diagnosis')
                print('2.Symptoms')
                print('3.Treatment')
                print('4.Doc_notes')
                print('5.visit_date')
                choice=int(input('enter  choice to update:'))
                if choice==1:
                    new_diagnosis=input('enter new diagnosis:')
                    i['Diagnosis']=new_diagnosis
                elif choice==2:
                    new_symptoms=input('enter new symptoms:')
                    i['Symptoms']=new_symptoms
                elif choice==3:
                    new_treatment=input('enter new treatment:')
                    i['Treatment']=new_treatment
                elif choice==4:
                    new_doc_notes=input('enter new doctor notes:')
                    i['Doc_notes']=new_doc_notes
                elif choice==5:
                    new_visit_date=input('enter new visit date(DD-MM-YYYY)')
                    i['Visit_date']=new_visit_date
                else:
                    print('invalid details')
                if choice in [1,2,3,4,5]:
                    print('sucessfully updated')
                    print(i)
                    break
        else:
            print('enter valid details to update')
    except ValueError:
        print('please enter valid details')


#
def delete_record():
    try:
        record_id=int(input('enter record id to delete:'))
        for i  in medical_records:
            if i['Record_id']==record_id:
                conformation=input('do you want to delete?(yes/no)')
                if conformation.lower()=='yes':
                    medical_records.remove(i)
                    print('remaining records:',medical_records)
                    print('sucessfully deleted')
                    break
                else:
                    print('deletion cancelled')
                    break
        else:
            print('record not found')
    except ValueError:
        print('please enter valid details')


#

