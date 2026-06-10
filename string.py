sample = "968-Maria, (Data Engineer;; 27y)"

# Remove unwanted characters
cleaned = sample.replace("(", "").replace(")", "").replace("y", "")
print(cleaned)

parts = cleaned.split(",")
print(parts)

name = parts[0].split("-")[1]
print(name)

job_age = parts[1].split(";;")
print(job_age)

job = job_age[0].strip()
print(job)

age = job_age[1].strip()
print(age)

# Display result
print(f"Name : {name}")
print(f"Job  : {job}")
print(f"Age  : {age}")