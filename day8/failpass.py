#this program will find a student is fail or pass 
m1=int(input("enter marks 1st subject"))
m2=int(input("enter marks 2nd subject"))
m3=int(input("enter marks 3rd subject"))
m4=int(input("enter marks 4th subject"))
m5=int(input("enter marks 5th subject"))
total=m1+m2+m3+m4+m5
percentage=total/5
if percentage >=33 :
    print(f"student  pass ")
else :
    print(f"student fail ")
    