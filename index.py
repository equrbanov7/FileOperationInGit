
# # testfile = open("testfile.txt", "w")
# # testfile.write("This is a test file.\n")
# # testfile.close()


# testfile = open("testfile.txt", "w")

# testfile.write("This is a test file.\n")
# testfile.write("This is the second line.\n")
# testfile.write("This is the third line.\n")



# testfile.close()


# fileRead = open("testfile.txt", "r").read()
# print(fileRead)

fileRead = open("testfile.txt", "r").readlines() # read filedaki her satırı ayrı bir eleman olarak alır ve listeye atar
print(fileRead)

# # sonda  /n leri silmek

# fileRead = open("testfile.txt", "r").readlines()
fileRead = [line.strip() for line in fileRead] # strip() ile satır sonundaki /n leri sileriz
# print(fileRead)


# # strip sadece baştaki ve sondaki boşlukları siler, ortadaki boşluklara dokunmaz

# takeData = input("Enter your name: ")

# testFileData = open("testfile.txt","w+") # w+ hem yazma hem okuma modunda açar, eğer dosya yoksa oluşturur  
# testFileData.write(takeData) # dosyaya kullanıcıdan alınan veriyi yaz
# testFileData.seek(0) # dosyanın başına git. Strip  icindeki 0, dosyanın başına gitmek için kullanılır. Eğer 1 yazarsak, dosyanın ortasına gideriz. Eğer 2 yazarsak, dosyanın sonuna gideriz.
# print(testFileData.read()) # dosyayı oku ve ekrana yaz


with open("testfile.txt", "w+") as testFileData: # with open kullanarak dosyayı açtık, bu sayede dosya ile işimiz bittiğinde otomatik olarak kapanır
    takeData = input("Enter your name: ")
    testFileData.write(takeData) # dosyaya kullanıcıdan alınan veriyi yaz
    testFileData.seek(0) # dosyanın başına git
    print(testFileData.read()) # dosyayı oku ve ekrana yaz


# try:
#     open("secondfile.txt", "x") # x modu, dosya yoksa oluşturur, varsa hata verir
# except FileExistsError:
#     print("The file already exists.")

# open("secondfile.txt", "x") # x modu, dosya yoksa oluşturur, varsa hata verir

# addingNewInfo = open("secondfile.txt", "a") # a modu, dosya yoksa oluşturur, varsa dosyanın sonuna ekler

# addingNewInfo.write("This is the first line.\n")

# addingNewInfo.write("Elvin\n")

# delete all

# filedelete = open("secondfile.txt", "w") # w modu, dosya yoksa oluşturur, varsa dosyanın içeriğini siler ve yeni içerik ekler

# filedelete.write("")

# delete current info and add new info


with open ("students.txt", "w") as filedelete: # w modu, dosya yoksa oluşturur, varsa dosyanın içeriğini siler ve yeni içerik ekler
    filedelete.write("Elvin.\n")
    filedelete.write("Ali.\n")
    filedelete.write("Veli.\n")
    filedelete.write("Ayşe.\n")
    filedelete.write("Fatma.\n")


# with open("students.txt", "r") as fileRead:
#     #print(fileRead.read())
#     allStudents = fileRead.readlines()
    
#     allStudents = [line.strip() for line in allStudents] # strip() ile satır sonundaki /n leri sileriz
    
#     print(allStudents)
    
# with open("students.txt", "a") as fileAdd:
#     fileAdd.write("Ahmet.\n")
#     fileAdd.write("Mehmet.\n")


# with open("students.txt", "r") as fileRead:
#     allStudents = fileRead.readlines()
#     allStudents = [line.strip() for line in allStudents] # strip() ile satır sonundaki /n leri sileriz
    
# print(allStudents)

# with open("students.txt", "w") as fileWrite:
#     for student in allStudents:
#         if student != "Veli.": # Veli'yi silmek istiyoruz
#             fileWrite.write(student + "\n") # diğer öğrencileri dosyaya yazıyoruz
#         else:
#             print("Veli has been removed from the file.")




# Json

# import json

student = {
    "name": "Elvin",
    "age": 25,
    "city": "Baku"
}
example = {1,2,3,2}
with open("student.json", "w") as file:
    json.dump(student, file)
    
    
# import json

# with open("student.json", "r") as file:
#     data = json.load(file)

# print(data)
# print(data["name"])

# import json

# student = {
#     "name": "Elvin",
#     "age": 25,
#     "city": "Baku"
# }

# with open("student.json", "w") as file:
#     json.dump(student, file, indent=4) # indent parametresi, json dosyasını daha okunabilir hale getirir, her seviyeyi 4 boşlukla girintiler

import json

students = [
    {
        "name": "Aysel",
        "age": 19,
        "grade": 85
    },
    {
        "name": "Murad",
        "age": 20,
        "grade": 72
    }
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)
    

with open("students.json", "r") as file:
    students = json.load(file)

for student in students:
    print(student["name"], student["grade"])
    
    
new_student = {
    "name": "Nigar",
    "age": 18,
    "grade": 91
}

students.append(new_student)

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)
    
with open("students.json", "r") as file:
    students = json.load(file)

new_students = []

for student in students:
    if student["name"] != "Murad":
        new_students.append(student)

with open("students.json", "w") as file:
    json.dump(new_students, file, indent=4)
    

# Create a JSON file with the following content:

# {
#     "employees": [
#         {
#             "name": "John Doe",   
#             "age": 30,
#             "department": "Sales"
#         },