
print("KIOSK HR: Cập Nhật Hồ sơ & Đăng giá KPI")
while True:
    while True:
        id = input("Id: ").strip()
        if id != "" :
            break
        else:
            print("Loi")
    while True:
        name = input("Name: ")
        if name != "" :
            break
        else :
            print("Loi!")
    while True :
        salary = float(input("Luong la: "))
        if salary >0 :
            break
        else :
            print("Loi")
    while True:
        score = float(input("Score (1.0 to 5.0) :"))
        if 1.0 <= score <= 5.0:
            break
        else:
            print("Loi")
    while True:
        experience = int(input("Kinh nghiem: "))
        if experience >= 0 :
            break
        else:
            print("Loi")
    print("Profile")
    print(f"- ID: {id}")
    print(f"- Name: {name}")
    print(f"- Salary: {salary} VND")
    print(f"- KPI Score: {score} / 5.0")
    print(f"- Experience: {experience} years")

    print("log he thong")
    print("id        ", type(id))
    print("name      ", type(name))
    print("alary     ", type(salary))
    print("score     ", type(score))
    print("experience", type(experience))

    choose = input("Do you want to enter another employee? (y/n): ").strip().lower()
    if choose != "y":
        print("bye!")
