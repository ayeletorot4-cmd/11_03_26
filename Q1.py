name= input("Enter name?")
email =input("Enter email?")
phone_number=input("Enter phone?")
job_title=input("Enter job title")

Business_Card_dict={"Name": name,
"Email": email,
"Phone": phone_number,
"Job Title": job_title }
print(Business_Card_dict)

print(f"--- Business Card --- ")
for key, value in Business_Card_dict.items():
    print(f"{key}: {value}")
