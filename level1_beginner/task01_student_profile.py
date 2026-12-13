"""Student Profile Card: read student details and show their types."""
# Keep each answer as text so the displayed types reflect input().
name = input()
age = input()
city = input()
language = input()
print("====== PROFILE CARD ======")
print(f"Name : {name} ({type(name).__name__})")
print(f"Age : {age} ({type(age).__name__})")
print(f"City : {city} ({type(city).__name__})")
print(f"Lang : {language} ({type(language).__name__})")
