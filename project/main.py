from project.helper.phone_helper import add_new_phone, show_all_peoples, search_people, edit_information, remove_people
from project.menu.phone_menu import show_menu, get_menu

peoples=[]
while True:
    show_menu()
    menu=get_menu()
    match menu:
        case 1:
            add_new_phone(peoples)
        case 2:
            show_all_peoples(peoples)
        case 3:
            search_people(peoples)
        case 4:
            edit_information(peoples)
        case 5:
            remove_people(peoples)
        case 6:
            break
        case _:
            print("لطفا اعداد 1تا6 رو انتخاب نمایید.")
