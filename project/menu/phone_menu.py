def show_menu():
    print("خوش آمدید")
    print("1.افزودن مخاطب جدید")
    print("2.نمایش تمام مخاطبین")
    print("3.جست‌وجو با نام")
    print("4.ویرایش اطلاعات مخاطب")
    print("5.حذف مخاطب")
    print("6.خروج از برنامه")
def get_menu():
    while True:
        menu=input("منو را انتخاب کنید:")
        if menu.isdigit():
            return int(menu)
