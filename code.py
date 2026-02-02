import qrcode

url=input("Enter the Url").strip()
file_path=r"C:\\Users\\pskot\\OneDrive\\Desktop\\save.png"



qr=qrcode.QRCode()
qr.add_data(url)

img=qr.make_image()

img.save(file_path)