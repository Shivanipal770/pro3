csv_file = "123, Shivani, 56, 2026-06-01,F"
print(csv_file.split(","))

print("ha"*7)

text = "Gippy"
print(text[0:3])

date = "2026-09-10"
print(date[0:4:2])

#Extract the date 
print (date[5:7])

#Extract the month
print(date[8:])

#White space removal
text_new = " Nancy "
print(text_new.lstrip(" "))
print(text_new.rstrip(" "))
print(text_new.strip(" "))

#Strip() can be used to remove anything from the text
text_nd ="88888hjklmnv000000".strip("8,0")
print(text_nd)

#Whitespace cleanup using len()
name ="Deendayalnadda    "
print(len(name))

name ="Deendayalnadda    "
print(len(name.strip()))

# Case Conversions
text2 = "NINEFIFTYSEVEN ONEHUNDRED TWENTYTHREE"
print(text2.lower())

text3 ="lower back is itching"
print(text3.upper())

#Without case conversion and cleaning

search = "   Email"
left =  " emAil"
print(search== left)

#With case conversion and cleaning 

search = "   Email".lower().strip()
left =  " emAil".lower().strip()
print(search== left)

sample = "968-Maria, (Data Engineer;; 27y)"


# Remove unwanted characters
cleaned = sample.replace("(", "").replace(")", "").replace("y", "")

# Split the string
parts = cleaned.split(",")

# Extract name
name = parts[0].split("-")[1]

# Extract job and age
job_age = parts[1].split(";;")

job = job_age[0].strip()
age = job_age[1].strip()

# Display result
print(f"Name : {name}")
print(f"Job  : {job}")
print(f"Age  : {age}")