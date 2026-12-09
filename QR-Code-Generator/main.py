import qrcode

qr = qrcode.QRCode()

text = input("Enter your text or URL here : ")

qr.add_data(text)

qr.make()

img = qr.make_image()

file_name = input("Enter the name for file to store QRcode : ") + ".png"

img.save(file_name)

img.show()

