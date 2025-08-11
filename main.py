import smtplib
from random import choice
import datetime as dt
import test
import pandas as pd
import os, random

email = test.email
password = test.code
today = dt.date.today()

connection = smtplib.SMTP("smtp.gmail.com", port=587)
connection.starttls()
connection.login(user=email, password=password)

df = pd.read_csv("birthdays.csv")

# Folder with templates
folder_path = "letter_templates"
files = os.listdir(folder_path)

# Check each row for birthday match
for _, row in df.iterrows():
    if row["month"] == today.month and row["day"] == today.day:
        name = row["name"]
        recipient_email = row["email"]

        # Pick a random letter template
        random_file = random.choice(files)
        with open(os.path.join(folder_path, random_file), "r") as file:
            contents = file.read()
            personalized = contents.replace("[NAME]", name)

        # Send email
        connection.sendmail(
            from_addr=email,
            to_addrs=recipient_email,
            msg=f"Subject:Happy Birthday!\n\n{personalized}"
        )

connection.close()
