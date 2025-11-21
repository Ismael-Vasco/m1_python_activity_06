import csv

LOGIN = 'login.csv'
USER = 'usuarios.csv'
# ------------------------ SECUNDARY FUNCTIONS ----------------------------------
def principal_menu():
    print('''
        ------------------------------------------------
                           \x1b[94mLOGIN MENU\x1b[0m
        ------------------------------------------------
                    1. LOGIN
                    2. REGISTER
          
                    3. EXIT
                      ''')

    while True:
        try:
            print()
            option = int(input("SELECT AN OPTION: \n"))
            if option > 0 and option <= 3:
                break
                
            else: 
                raise Exception
        except:
            print('''
        ------------------------------------------------
                  \x1b[31mPLEASE SELECT A CORRECT OPTION\x1b[0m
        ------------------------------------------------
                      ''')
    
    return option

def initialize(FILE):
    try:
        with open(FILE, newline='') as f:
            file = csv.reader(f)
            info = []
            for i in file:
                info.append(i)
        return info
    except:
        print('''
        ------------------------------------------------
                    DOCUMENT NOT FOUND!
        ------------------------------------------------
                      ''')

def save_info_in_csv(FILE,data):
    try:
        with open(FILE,'a', newline='') as f:
            writer = csv.writer(f)

            writer.writerow(data)

            return True

    except:
        print('''
        ------------------------------------------------
                    DOCUMENT NOT FOUND!
        ------------------------------------------------
                      ''')
        return False

def search(FILE,email, password):
    file = initialize(FILE)

    for i in file:
        if i[1] == email and i[2] == password:
            return True,i
    
    return False, None

def copy_informatio_withot_password(FILE_1, FILE_2):
    try:
        with open(FILE_1,'r', newline='') as login:
            file_1 = csv.reader(login)

            with open(FILE_2,'w', newline='') as user:
                file_2 = csv.writer(user)
                for i in file_1:
                    file_2.writerow(i[:2]+i[2+1:])
        return True

    except:
        print('''
        ------------------------------------------------
                    DOCUMENT NOT FOUND!
        ------------------------------------------------
                      ''')
        return False


# -------------------------- MAIN FUNCTIONS -------------------------------------
def login(counter):
    print()
    print('''
        ------------------------------------------------
                         \x1b[94mLOG IN PAGE\x1b[0m
        ------------------------------------------------
                      ''')
    while True:
        print(f'''
        ------------------------------------------------
              \x1b[94mYOU ONLY HAVE {counter} CHANCES TO LOG IN\x1b[0m
        ------------------------------------------------
                      ''')
        email = input("PLEASE ENTER YOUR EMAIL: \n")
        print()
        password = input("PASSWORD: \n")

        flag,user = search(LOGIN,email, password)

        if flag:
            print(f'''
        ------------------------------------------------
                   \x1b[32mWELCOME TO YOUR PAGE {user[0].upper()}\x1b[0m
        ------------------------------------------------
                      ''')
            
            copy_informatio_withot_password(LOGIN, USER)
            return login_main(user)
        else:
            if counter == 1:
                print('''
        ------------------------------------------------
                      \x1b[31mWRONG CREDENTIALS\x1b[0m
        ------------------------------------------------
                      ''')
                return main()
                
            else:
                counter -= 1      
    main()

def register():
    print()
    print('''
        ------------------------------------------------
                        \x1b[94mREGISTER PAGE\x1b[0m
        ------------------------------------------------
                      ''')
    name = input("PLEASE ENTER YOUR NAME: \n")
    email = input("PLEASE ENTER YOUR EMAIL: \n")
    passsword = input("PASSWORD: \n")

    data = [name, email, passsword]

    
    
    flag,user = search(LOGIN,email,passsword)

    if flag:
        print(f'''
        ------------------------------------------------
                   \x1b[91mCREDENTIALS ALREADY EXIST!\x1b[0m 
        ------------------------------------------------
        ''')
        return main()

    print('''
        ------------------------------------------------
                    \x1b[92mUSER REGISTRED CORRECTLY\x1b[0m
        ------------------------------------------------''' if save_info_in_csv(LOGIN,data) else '''
        ------------------------------------------------
                        \x1b[91mUSER NOT REGISTRED\x1b[0m
        ------------------------------------------------''')
    main()


# -------------------------- LOGIN MENU -----------------------------------------
def crud_menu(user):
    print(f'''
        HI, {user[0].upper()}
        ------------------------------------------------
                          \x1b[94mCRUD MENU\x1b[0m
        ------------------------------------------------
                    1. CREATE USER
                    2. LIST USERS
                    3. UPDATE USERS BY EMAIL
                    4. REMOVE USER
                    5. SEARCH USER BY EMAIL
                    6. LOG OUT 

          
    ''')
    while True:
        try:
            print()
            option = int(input("SELECT AN OPTION: \n"))
            break
        except:
            print('''
        ------------------------------------------------
                  \x1b[31mPLEASE SELECT A CORRECT OPTION\x1b[0m
        ------------------------------------------------
                      ''')
    return option

# -------------------------- LOG IN MAIN FUNCTIONS ------------------------------
def create_user(user):
    print()
    print(f'''
        HI, {user[0].upper()}
        ------------------------------------------------
                        \x1b[94mCREATE USER\x1b[0m
        ------------------------------------------------
                      ''')
    
    
    name = input("PLEASE ENTER A NAME: \n")
    email = input("PLEASE ENTER A EMAIL: \n")

    flag,user_info = search_user_by_email(email)

    if flag:
        print(f'''
        ------------------------------------------------
                   \x1b[91mCREDENTIALS ALREADY EXIST!\x1b[0m 
        ------------------------------------------------
        ''')
    else:
        save_info_in_csv(USER, [name,email])
        print('''
        ------------------------------------------------
                    \x1b[92mUSER REGISTRED CORRECTLY\x1b[0m
        ------------------------------------------------
        ''')

    return login_main(user)
    
def list_user(user):
    print()
    print(f'''
        HI, {user[0].upper()}
        ------------------------------------------------
                         \x1b[94mSHOW USERS\x1b[0m 
        ------------------------------------------------
        ''')
    file = initialize(USER)

    for i in file:
        print(f'''
        ------------------------------------------------
            NAME: {i[0]}
            EMAIL: {i[1]}
        ------------------------------------------------        
        ''')

    return login_main(user)

def search_user_by_email(email):
    file = initialize(USER)

    for i in file:
        if i[1] == email:
            return True,i
    
    return False, None

def update_user_by_email(user):
    print(f'''
        HI, {user[0].upper()}
        ------------------------------------------------
                     \x1b[94mUPDATE USER BY EMAIL\x1b[0m
        ------------------------------------------------
        ''')
    
    email = input("PLEASE ENTER A EMAIL TO UPDATE: \n")
    print()
    flag,user_info = search_user_by_email(email)
    


    if flag:
        file = initialize(USER)
        new_name = input("PLEASE ENTER A NEW NAME: \n")
        print()
        new_email = input("PLEASE ENTER A NEW EMAIL: \n")
        print()

        index = file.index([user_info[0],user_info[1]])
        file[index] = [new_name,new_email]

        with open(USER, 'w') as f:
            writer = csv.writer(f)
    
            for i in file:
                    writer.writerow(i)

        print('''
        ------------------------------------------------
                    \x1b[92mUSER UPDATED CORRECTLY\x1b[0m
        ------------------------------------------------
        ''')
    else:
        print(f'''
        ------------------------------------------------
                         \x1b[91mUSER NOT FOUND!!\x1b[0m 
        ------------------------------------------------
        ''')


    return login_main(user)

def delete_user_by_email(user):
    print(f'''
        HI, {user[0].upper()}
        ------------------------------------------------
                     \x1b[94mDELETE USER BY EMAIL\x1b[0m
                
        ------------------------------------------------
        ''')
    
    email = input("PLEASE ENTER A EMAIL TO REMOVE: \n")
    print()
    flag,user_info = search_user_by_email(email)
    


    if flag:
        file = initialize(USER)
        index = file.index([user_info[0],user_info[1]])
        file.pop(index)

        with open(USER, 'w') as f:
            writer = csv.writer(f)
    
            for i in file:
                    writer.writerow(i)

        print('''
        ------------------------------------------------
                    \x1b[92mUSER DELETED CORRECTLY\x1b[0m
        ------------------------------------------------
        ''')
    else:
        print(f'''
        ------------------------------------------------
                         \x1b[91mUSER NOT FOUND!!\x1b[0m 
        ------------------------------------------------
        ''')


    return login_main(user)


def show_user_searched(user):
    print(f'''
        HI, {user[0].upper()}
        ------------------------------------------------
                        \x1b[94mSEARCH USER BY ID\x1b[0m
        ------------------------------------------------
        ''')
    email = input("PLEASE ENTER A EMAIL TO SEARCH: \n")
    flag,user_info = search_user_by_email(email)
    print(f'''
        ------------------------------------------------
                NAME: {user_info[0].upper()}
                EMAIL: {user_info[1]}
        ------------------------------------------------
        ''' if flag else '''
        ------------------------------------------------
                       \x1b[31mUSER NOT FOUND!!\x1b[0m
        ------------------------------------------------
        ''')
    return login_main(user)
# ------------------------- LOG IN MENU
def login_main(user):
    option = crud_menu(user)

    match option:
        case 1:
            create_user(user)
        case 2:
            list_user(user)
        case 3:
            update_user_by_email(user)
        case 4:
            delete_user_by_email(user)
        case 5:
            show_user_searched(user)
        case 6:
            print(f'''
        ------------------------------------------------
                      IT WAS A PLEASURE!!
                 \x1b[36mLOGGING OUT FROM {user[0].upper()} COUNT\x1b[0m
        ------------------------------------------------
                      ''')
            main()
        case _:
            print('''
        ------------------------------------------------
                  \x1b[31mPLEASE SELECT A CORRECT OPTION\x1b[0m
        ------------------------------------------------
                      ''')
            login_main(user)

# -------------------------- MAIN -----------------------------------------------
def main():
    option = principal_menu()

    match option:
        case 1:
            counter = 3
            login(counter)

        case 2:
            register()
        case 3:
            print('''
        ------------------------------------------------
                      \x1b[36mIT WAS A PLEASURE!!\x1b[0m
        ------------------------------------------------
                      ''')
            exit()
        case _:
            print('''
        ------------------------------------------------
                  \x1b[31mPLEASE SELECT A CORRECT OPTION\x1b[0m
        ------------------------------------------------
                      ''')

main()