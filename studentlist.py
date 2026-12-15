stu_list = []
def stu_remove():
    while True:
        stu_rem = input("Enter Name:")
        if stu_rem == '0':
            break
        if stu_rem == '':
            continue
        if stu_rem in stu_list:
            stu_list.remove(stu_rem)
            print("Remove successful")
        else:
            print("Name is not exit")
        
def stu_add():
    while True:
        stu_name = input("Enter Name:")
        if stu_name == '0':
            break
        if stu_name == '':
            continue
        stu_list.append(stu_name)
        print("Success")

def stu_view():
    if len(stu_list) == 0:
        print("Empty")
    else:
        print("List of students:", stu_list)

while True:
    print("1. if you want to add student")
    print("2. if you want to remove student")
    print("3. if you want to see student list")
    print("4. Exit")
    choice = input("Enter 1,2,3,4:")
    if choice == '1':
        stu_add()
    elif choice == '2':
        stu_remove()
    elif choice == '3':
        stu_view()
    elif choice == '4':
        print("thank you")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")  

