from pyscript import document, display

def generate_message(event):

    name = document.getElementById("name").value #will get the values the user types in
    age = document.getElementById("age").value
    school = document.getElementById("school").value


    output_div = document.getElementById("output") #where the message will be displayed
    output_div.innerText = ""

    
    profile = f"""
Student Profile
\tName   : {name}
\tAge    : {age}
\tSchool : {school}

{name} is currently {age} years old and studies at {school} ⟢""" #the message that will be displayed with the values the user typed in!!

    output_div.innerText = profile #this is gonna display the message in the output div

document.getElementById("generate-btn").addEventListener("click", generate_message)
