
# ----------------------------------------------- N O T I C E ------------------------------------------------------

# Amazon keep changing their HTML which may mess up with this code. I'll try to update as much as possible

# ------------------------------------------------------------------------------------------------------------------


import os
from bs4 import BeautifulSoup
import requests
import smtplib
from dotenv import load_dotenv

load_dotenv()
send_address = os.getenv("SMTP_ADDRESS")
receiver_address = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_PASSWORD")

headers = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "en-GB,en;q=0.9",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "cross-site",
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.3 Safari/605.1.15",

}
URL = "https://www.amazon.com/dp/B0DKDYC2BT/ref=sspa_dk_detail_1?pd_rd_i=B0DKDYC2BT&pd_rd_w=zgwNk&content-id=amzn1.sym.7446a9d1-25fe-4460-b135-a60336bad2c9&pf_rd_p=7446a9d1-25fe-4460-b135-a60336bad2c9&pf_rd_r=4AK8N8KHXGXS5BXXPD5H&pd_rd_wg=NlwuI&pd_rd_r=1d2f43c4-de40-41de-9c43-75d8c85cb860&s=pc&sp_csd=d2lkZ2V0TmFtZT1zcF9kZXRhaWw&th=1"

response = requests.get(URL, headers={"Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "en-GB,en;q=0.9",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "cross-site",
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.3 Safari/605.1.15",})
amazon_webpage = response.text


soup = BeautifulSoup(amazon_webpage,"html.parser")

# box = soup.find(name="div", class_="a-spacing-top-mini")

price = soup.find(class_ = "a-price-whole")
price_decimal = soup.find(class_ = "a-price-fraction")

full_price = price.getText() + price_decimal.getText()
print(f"${full_price}")
float_price = float(full_price.replace(",",""))

if float_price < 1000:
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:  # <---- Creating the SMTP connection
        connection.starttls()
        connection.login(user=send_address, password=password)
        connection.sendmail(
            from_addr=send_address,  # <---- Sender Address
            to_addrs=receiver_address,  # <---- Receiver Address
            msg=f"Subject:Amazon Price Alert!\n\nThe Price of the HP Elitebook 660 G11 Business Laptop 💻 is on sale for ${full_price}.\nGet it Now! 🤩\n{URL}".encode("utf-8")# <---- Contents of the Email ('Subject' and 'Body') / Encodes text to contain emojis
        )
