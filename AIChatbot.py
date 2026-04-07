print("Hello, what is you name?") #Ask the user for name
name = input()

while True: #Initialise loop for error handling for age related questions
    print(f"Nice to meet you {name}. How old are you?") #Obtain age from user
    age = int(input())

    if age < 0 or age > 150: #Invalid age handling
        print("Please enter a valid age")
        continue

    elif age < 18: #Child related questions
        print(f"You're a child of age {age}")
        print("What are you studying these days?") #Obtain field of study/education
        child_study = input()
        print(f"That's great that you're studying {child_study}")
        break

    elif age < 65: #Adult related questions
        print(f"You're an adult of age {age}")
        print("Are you currently working? (yes/no) ") #Obtain employment status
        employment = input().lower()

        if employment == "yes": #Ask questions to an employed person
            print("Oh good, what occupation are you working in?") #Obtain occupation
            work = input()
            print("So, you work as a {work}. Great")

        else: #Motivate an unemployed person
            print("No problem you can get a job soon I believe in you.")

        break

    else: #Senior citizen related questions
        print(f"You're a senior citizen of age {age}")
        print("Are you retired from your previous occupation? (yes/no) ") #Obtain retirement status
        retirement = input().lower()

        if retirement == "yes": #Hope for their well being
            print("Hope you're doing well now.")

        else: #Appreciate their hardwork
            print("Wow, you're a dedicated person!")

        break

print("Which country do you come from?") #Ask their country
country = input().lower() 

if country == "india": #If india then ask state
    print("You're from India that's great, which state are you from?")
    state = input().lower()
    print(f"You're from {state}, nice! It's one of my favourite states in India.")

else: #All the other countries
    print(f"Wow, so you're from {country}, must be amazing to live there isn't it?")

print(f"It's been lovely chatting with you {name}, Goodbye!")