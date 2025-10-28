import pickle

#Accepting data for patient
def insertRec():
    phoneno= int(input('Enter No.'))
    name = input(('Enter Name:'))
    address= input('Enter address:')
    
    #Creating the dictionary on patient details
    rec = {'Name':name,'Address':address,'Phoneno':phoneno}

    #Writing the Dictionary
    f = open('patient.dat','ab')
    pickle.dump(rec,f)
    f.close()


#Reading the records of patient
def readRec():
    f=open('patient.dat','rb')
    while True:
        try:
            work=pickle.load(f)
            print('PhoneNo:',work['Phoneno'])
            print('Name:',work['Name'])
            print('Address:',work['Address'])
        except EOFError:
            break;
    f.close()
#Searching a record based on Phoneno
def searchPhoneno(p):
    f = open('patient.dat','rb')
    flag = False
    while True:
        try:
            rec = pickle.load(f)
            if rec['Phoneno'] == r:
                print('Phone Num:',rec['Phoneno'])
                print('Name:',rec['Name'])
                print('Address:',rec['Address'])
                flag = True
        except EOFError:
            break
    if flag == False:
        print('No Records found')
    f.close()
    
#Address Modification for a Phoneno
def updateAddress(r,m):
    f = open('patient.dat','rb')
    reclst = []
    while True:
        try:
            rec = pickle.load(f)
            reclst.append(rec)
        except EOFError:
            break
    f.close()
    for i in range (len(reclst)):
        if reclst[i]['Phoneno']==r:
            reclst[i]['Address'] = m
    f = open('patient.dat','wb')
    for x in reclst:
        pickle.dump(x,f)
    f.close()
#Deleting a record based on Phoneno
def deleteRec(r):
    f = open('patient.dat','rb')
    reclst = []
    while True:
        try:
            rec = pickle.load(f)
            reclst.append(rec)
        except EOFError:
            break
    f.close()
    f = open('patient.dat','wb')
    for x in reclst:
        if x['Phoneno']==r:
            continue
        pickle.dump(x,f)
    f.close()
#Accepting data for doctor
def doctorinsertRec():
    phoneno= int(input('Enter No.'))
    name = input(('Enter Name:'))
    address= input('Enter address:')
    
    #Creating the dictionary on doctor details
    rec = {'Name':name,'Address':address,'Phoneno':phoneno}

    #Writing the Dictionary
    f = open('doctor.dat','ab')
    pickle.dump(rec,f)
    f.close()

#Reading the records of doctor
def doctorreadRec():
    f=open('doctor.dat','rb')
    while True:
        try:
            work=pickle.load(f)
            print('Phoneno:',work['Phoneno'])
            print('Name:',work['Name'])
            print('Address:',work['Address'])
        except EOFError:
            break;
    f.close()

readRec()

#Searching a doctor record based on Phoneno
def searchPhoneno(p):
    f = open('doctor.dat','rb')
    flag = False
    while True:
        try:
            rec = pickle.load(f)
            if rec['Phoneno'] == r:
                print('Phone Num:',rec['Phoneno'])
                print('Name:',rec['Name'])
                print('Address:',rec['Address'])
                flag = True
        except EOFError:
            break
    if flag == False:
        print('No Records found')
    f.close()

#doctor Address Modification for a Phoneno
def updatedoctorAddress(r,m):
    f = open('doctor.dat','rb')
    reclst = []
    while True:
        try:
            rec = pickle.load(f)
            reclst.append(rec)
        except EOFError:
            break
    f.close()
    for i in range (len(reclst)):
        if reclst[i]['Phoneno']==r:
            reclst[i]['Address'] = m
    f = open('doctor.dat','wb')
    for x in reclst:
        pickle.dump(x,f)
    f.close()
    
#Deleting a record based on Phoneno
def deletedoctorRec(r):
    f = open('doctor.dat','rb')
    reclst = []
    while True:
        try:
            rec = pickle.load(f)
            reclst.append(rec)
        except EOFError:
            break
    f.close()
    f = open('doctor.dat','wb')
    for x in reclst:
        if x['Phoneno']==r:
            continue
        pickle.dump(x,f)
    f.close()


    

        


while True:
    
     print('Type 1 to insert patient rec')
     print('Type 2 to display patient rec')
     print('Type 3 to Search Phoneno')
     print('Type 4 to update Address.')
     print('Type 5 to delete a Record.')
     print('Type 6 to insert doctor rec')
     print('Type 7 to doctor read rec')
     print('Type 8 to Search Phoneno')
     print('Type 9 to update doctor Address.')
     print('Type 10 to delete a record')     
     
     choice = int(input('Enter you choice:'))
     if choice == 1:
        insertRec()
     if choice == 2:
        readRec()
     if choice == 3:
        r = int(input('Enter a Phoneno to search:'))
        searchPhoneno(r)
     if choice == 4:
        r = int(input('Enter a Phoneno:'))
        m = int(input('Enter new Address:'))
        updateAddress(r,m)
     if choice == 5:
        r = int(input('Enter a Phoneno:'))
        deleteRec(r)
     if choice == 6:
        doctorinsertRec()
     if choice == 7:
        doctorreadRec()
     if choice == 8:
        r = int(input('Enter a Phoneno to search:'))
        searchPhoneno(r)
     if choice == 9:
        r = int(input('Enter a Phoneno:'))
        m = input('Enter doctor new Address:')
        updatedoctorAddress(r,m)
     if choice ==10:
        r = int(input('Enter a Phoneno:'))
        deleteRec(r)
     
     
        
    
     
        

