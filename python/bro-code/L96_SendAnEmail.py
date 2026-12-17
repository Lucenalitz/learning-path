import smtplib

sender = "mickey@gmail.com"
receiver = "goofy@gmail.com"
password = "password123"
subject = "Python Email Test"
body = "I wrote an email using Python! :D"

# Header
message = f"""From: {sender}
To: {receiver}
Subject: {subject}\n
{body}
"""

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()

try:
    server.login(sender,password)
    print("Logged in...")
    server.sendmail(sender, receiver, message)
    print("Email has been sent")

except smtplib.SMTPAuthenticationError:
    print("Unable to sign in")