from project.models.people import People


def add_new_phone(peoples):
    while True:
        name = input("نام:").strip()
        if name:
            break
        print("نام نمیتواند خالی باشد.")
    while True:
        family = input("نام خانوادگی:").strip()
        if family:
            break
        print("نام خانوادگی نمیتواند خالی باشد.")
    while True:
        phone_number = input("شماره تلفن:").strip()
        if phone_number:
            break
        print("شماره تلفن نمیتواند خالی باشد.")
    for people in peoples:
        if people.phone_number == phone_number:
            print("این شماره موبایل مربوط به یک نفر دیگر ثبت شده است.")
            break
    else:
        peoples.append(People(name, family, phone_number))
        print(f"{name} ثبت شد")


def show_all_peoples(peoples):
    if len(peoples) == 0:
        print("لیست خالی است.")
    else:
        num = 1
        for people in peoples:
            print(f"{num}.{people.show_people()}")
            num += 1


def search_people(peoples):
    found = False
    name = input("نام خود را وارد کنید:")
    for people in peoples:
        if people.name == name:
            print(f"{people.show_people()}")
            found = True
    if not found:
        print("با این شماره کسی را ثبت نکرده اید.")


def edit_information(peoples):
    phone_number = input("شماره موبایل خود را وارد کنید:")
    for people in peoples:
        if people.phone_number == phone_number:
            name = input("نام جدید:")
            family = input("نام خانوادگی جدید:")
            people.set_info(name, family)
            break
    else:
        print("کاربری با این شماره تلفن یافت نشد")


def remove_people(peoples):
    phone_number = input("شماره موبایل خود را وارد کنید:")
    for people in peoples:
        if people.phone_number == phone_number:
            peoples.remove(people)
            print(f"{people.name} حذف شد.")
            break
    else:
        print("کاربری با این شماره تلفن یافت نشد")
