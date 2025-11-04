import qrcode

data = input("Insert the url you want to convner to qr: ")
qr_image = qrcode.make(data)

filename = input("Name your file as: ")
qr_image.save(filename)

print("The file is created successfully")