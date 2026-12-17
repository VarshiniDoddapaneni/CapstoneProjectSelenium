
from openpyxl import load_workbook


workbook = load_workbook("TestData.xlsx")
sheet = workbook["LoginData"]

user_id = input("Enter your Guru99 User ID: ")
password = input("Enter your Guru99 Password: ")

sheet["B1"] = user_id
sheet["B2"] = password

workbook.save("TestData.xlsx")
workbook.close()

print("Credentials saved successfully!")
