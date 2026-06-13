import time
attempts = 0
name = "non"   
password = "1234"
height = 170
age = 20

while True:
    name = input("กรุณาใส่ชื่อ:")
    password = input("รหัสผ่าน:")
    
    if name == "non" and password == "1234":
        print("เข้าสู่ระบบสำเร็จ")
        print(f"ยินดีต้อนรับ {name}")
    
    else:name != "non" and password != "1234"
        print("เข้าสู่ระบบไม่สำเร็จ")
        attempts += 1
        if attempts >= 2:
            def lock_account():
                print("ล็อกบัญชีผู้ใช้งาน")
                lock_account()
                time.sleep(10)
        
    while True:
        print("1.เปลี่ยนรหัสผ่าน")
        print("2.ออกจากโปรแกรม")
        print("3.ดูข้อมูลผู้ใช้งาน")
        menu = input("เลือกเมนู: ")
        if menu == "1":
            print("ยืนยันการเปลี่ยนรหัสผ่านหรือไม่? (y/n): ")
        if input() == "y":
            def change_password():
                print("กรุณาใส่รหัสผ่านใหม่")
            change_password()
            input_password_change = input("กรุณาใส่รหัสผ่านใหม่")
            print(f"รหัสผ่านของคุณถูกเปลี่ยนเป็น {input_password_change}") 
            pass  
        if input() == "n":
            pass 

        if menu == "2":
            barak = input("คุณต้องการออกจากระบบหรือไม่? (y/n): ")
        if barak == "y":
            def logout():
                print("ออกจากระบบสำเร็จ")
            logout()
            pass

        elif barak == "n":
            pass

        if menu == "3":
            print(f"ชื่อของคุณคือ {name}")
            print(f"รหัสผ่านของคุณคือ {password}")
            print(f"อายุของคุณคือ {age} ปี")
            print(f"ส่วนสูงของคุณคือ {height} ซม")

       
   
"ตรวจงาน"
