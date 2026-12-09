import qrcode

text = input("Enter your text or URL here : ")
size = int(input("Enter the size of QR code (max:20) : "))

qr = qrcode.QRCode(box_size=size)

qr_color = input("Enter Qr color : ")

bg_color = input("Enter background color : ")

qr.add_data(text)

qr.make()

img = qr.make_image(fill_color=qr_color, back_color=bg_color)

file_name = input("Enter the name for file to store QRcode : ") + ".png"

img.save(file_name)

img.show()
