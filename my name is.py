while True:
    input_name = (input("กรุณาใส่ชื่อของคุณ: "))
    input_age = int(input("กรุณาใส่อายุของคุณ: "))
    input_height = int(input("กรุณาใส่ส่วนสูงของคุณ: "))

    if input_name == "non" and input_height == 170:
       print("ข้อมูลถูกต้อง")
       break

    else:
        print("ข้อมูลไม่ถูกต้อง กรุณาลองใหม่อีกครั้ง")

if input_age < 12:
    age_group = "วัยเด็ก"

elif input_age < 18:
    age_group = "เยาวชน"

elif input_age < 60:   
    age_group = "วัยทำงาน"

elif input_age >= 60:
    age_group = "ผู้สูงอายุ"

print(f"ชื่อของคุณคือ {input_name}")
print(f"อายุของคุณคือ {input_age} ปี {age_group}")
print(f"ส่วนสูงของคุณคือ {input_height} ซม")