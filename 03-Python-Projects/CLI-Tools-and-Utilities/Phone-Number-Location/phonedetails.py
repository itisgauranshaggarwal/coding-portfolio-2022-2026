import phonenumbers 
from phonenumbers import timezone,geocoder,carrier
while True:
    naumber = input("ENter your number (+__ __________): ")
    phone=phonenumbers.parse(naumber)
    time = timezone.time_zones_for_number(phone)
    car = carrier.name_for_number(phone,'en')
    reg=geocoder.description_for_number(phone,'en')
    print(phone)
    print(time)
    print(car)
    print(reg)