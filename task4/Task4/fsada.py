import smtplib

server = smtplib.SMTP("smtp.office365.com", 587)
server.starttls()
server.login("fastapi123@outlook.com", "rlxdcplzsogjkuki")
print("Connection successful!")
server.quit()
