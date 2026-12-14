departments=[]
def department_menu():
    while True:
        print('-----department menu----')
        print('1.add department')
        print('2.view  department')
        print('3.search department')
        print('4.update department')
        print('5.delete department')
        print('6.back to menu')
        try:
            choice=int(input('enter your choice:'))
        except ValueError:
            print('please enter valid details')
            continue
        if choice==1:
            add_department()
        elif choice==2:
            view_department()
        elif choice==3:
            search_department()
        elif choice==4:
            update_department()
        elif choice==5:
            delete_department()
        elif choice==6:
            break
        else:
            print('invalid choice')





#

def  add_department():
    depart_id=len(departments)+1
    name=input('enter department name:')
    location=input('enter department location:')
    hod=input('enter department head:')
    contact=input('enter department contact:')
    department={
        'Depart_id':depart_id,
        'Name':name,
        'Location':location,
        'HOD':hod,
        'Contact':contact
    }
    departments.append(department)
    print(departments)
 

#
def view_department():
    if not departments:
        print('no departments found')
    else:
        for i in departments:
            print('department details:',i)

  
def search_department():
    try:
        search_department_id=int(input('enter department id :'))
        for i in departments:
            if i['Depart_id']==search_department_id:
                print('department details:',i)
                break
        else:
            print('derpartment not found')
    except ValueError:
        print('please enter valid details')


#
def update_department():
    try:
        department_id=int(input('enter department to update:'))
        for i in departments:
            if i['Depart_id']==department_id:
                print('1.Name')
                print('2.Location')
                print('3.HOD')
                print('4.contact')
                choice=int(input('enter choice to update:'))
                if choice==1:
                    new_name=input('enter new name:')
                    i['Name']=new_name
                elif choice==2:
                    new_location=input('enter new location:')
                    i['Location']=new_location
                elif choice==3:
                    new_hod=input('enter new hod:')
                    i['HOD']=new_hod
                elif choice==4:
                    new_contact=input('enter new contact:')
                    i['Contact']=new_contact
                else:
                    print('invalid choice')
                    break
                if choice in[1,2,3,4]:
                    print('sucessfully updated')
                    print(i)
                    break
        else:
            print('please enter valid department')
    except ValueError:
        print('please enter valid details')


#
def  delete_department():
    try:
        department_id=int(input('enter department id to delete:'))
        for i in departments:
            if i['Depart_id']==department_id:
                conformation=input('do you want to delete?(yes/no)')
                if conformation.lower()=='yes':
                    departments.remove(i)
                    print('Remaining departments:',departments)
                    print('sucessfully deleted')
                    break
                else:
                    print('deletion cancelled')
                    break
        else:
            print('please enter valid department')
    except  ValueError:
        print('please enter valid details')


#


