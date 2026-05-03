import qrcode 

#taking input from the user(upi)
upi_id= input("Enter your UPI ID: ")

#upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE
#defining the payment URL based on the UPI ID and the payment app


phonepay_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
paytem_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
google_pay_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"

#create QR code for for each payment app
phonepe_qr = qrcode.make(phonepay_url)
paytem_qr = qrcode.make(paytem_url)
google_pay_qr = qrcode.make(google_pay_url)

#save the QR code as an image file
phonepe_qr.save("phonepe_qr.png")
paytem_qr.save("paytem_qr.png")
google_pay_qr.save("google_pay_qr.png")

#Display the QR code to the user u\install pil /pillow library to display the QR code
phonepe_qr.show()
paytem_qr.show()
google_pay_qr.show()

