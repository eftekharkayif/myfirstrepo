from http import server
import smtplib
sender_email ="mdshakil.khan8032@gmail.com"
receiver_email ="shakil.dreamers@gmail.com"
app_password ="qqjl rswk 11jk nsvk"
subject    ="My first Python Email bot"
body ="Hello, I am a Python Email bot. I hope you will like it. Thanks for using it. Have a nice day."
message =f"Subject: {subject} \n\n {body}"
try:
    print("Connecting to the mail server...")
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    print("Logging gmail with the secret code...")
    server.login(sender_email, app_password)
    print("Sending the email...")
    server.sendmail(sender_email, receiver_email, message)
    print("Email sent successfully!")
except Exception as error:
    print(f"Error: {error}")
finally:
    server.quit()



# import requests
# import setplib

# FROM CURRENCY = "USD"
# TO CURRENCY "B07

# SENDER EMAIL = "yousufalan1326@gmail.com"
# RECEIVER EMAIL "urmyousuf13@gmail.com"
# APP PASSWORD "vtfr en fvec tsyx"