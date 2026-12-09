import qrcode

text = input("Enter your text or URL here : ")

if not text.strip():
    print("Text or URL cannot be empty...")
    exit()

try : 
    size = int(input("Enter the size of QR code (max:20) : "))

    if size not in range(1,21):
        raise ValueError("Size must be in between 1-20")

except ValueError:
    print("Enter a valid numeric value between 1-20.")
    exit()

qr = qrcode.QRCode(box_size=size)

qr_color = input("Enter Qr color : ")

bg_color = input("Enter background color : ")

qr.add_data(text)

qr.make()

img = qr.make_image(fill_color=qr_color, back_color=bg_color)

file_name = input("Enter the name for file to store QRcode : ") 

if not file_name.strip():
    print("File name cannot be empty...")
    exit()

file_name += ".png"

try:
    img.save(file_name)

    img.show()
except OSError:
    print("Unable to save the QR code image.")
