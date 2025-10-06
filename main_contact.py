# CONTACT INFO
from pyscript import display, document
def show_contact_info():
    display("📍 123 Sneaker Street, San Juan, Philippines", target="div1")
    display("📞 (123) 456-7890 | (0912) 345-6789", target="div2")
    document.getElementById("div3").innerHTML = (
        "📧 info@purekickz.com<br>support@purekickz.com"
    )

# SUBMIT FORM
def submit(event):
    name = document.getElementById("name").value
    email = document.getElementById("email").value
    message = document.getElementById("message").value
    output = f"Thank you, {name}! Your message has been received."
    document.getElementById("output").innerText = output

# RESET FORM
def reset(event):
    document.getElementById("name").value = ""
    document.getElementById("email").value = ""
    document.getElementById("message").value = ""
    document.getElementById("output").innerText = ""
    show_contact_info()

#RUN PAGE INFO
show_contact_info()
