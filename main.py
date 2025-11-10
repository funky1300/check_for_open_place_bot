import smtplib 
from email.message import EmailMessage
from get_text_from_image import extract_text_from_image, capture_element_screenshot
import time


serch_text = """יום אורחות.
/"""

URL_TO_CAPTURE = "https://airtable.com/appFAv4E5svcIzZuW/pagx1Z5xjJ7bCOXR3/form?prefill_recordid=recbCo8FHtpSLn22j&prefill_branch=rechTvNS0QZs2xn6a&hide_recordid=true&hide_branch=true"
ELEMENT_TO_CAPTURE = '[data-testid="foreignRowSelectorDialog"]'
OUTPUT_FILE = "search_box_clip.png"
BUTTON_SELECTOR = 'button:has-text("Add record")'
        

password = "kzyq jgmi mkur uabo"
msg = EmailMessage()
msg['Subject'] = "*יש ימים פתוחים !!!!*"
msg['From'] = "evyatar.aviel2@gmail.com"
msg["To"] = "evyatar@drormeshalev.co.il"
msg.set_content(URL_TO_CAPTURE)



capture_element_screenshot(URL_TO_CAPTURE, ELEMENT_TO_CAPTURE, BUTTON_SELECTOR, OUTPUT_FILE)


text = extract_text_from_image('search_box_clip.png', lang='heb', preprocess='thresh')

f = open("text.txt","w")
f.write("")
f.write(text)


if(serch_text != text):
	print("\nthere are open days!!! \n")
	try:
		with open(OUTPUT_FILE, "rb") as img:
			img_data = img.read()
			msg.add_attachment(img_data, maintype="image", subtype="png", filename=OUTPUT_FILE)
		with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
			smtp.login("evyatar.aviel2@gmail.com", password)
			print("Login successful.")
			
			smtp.send_message(msg)
			print("Email sent successfully!")

	except Exception as e:
		print(f"An error occurred: {e}")
else:
	print(" \nthere are no open days ):\n\n")
