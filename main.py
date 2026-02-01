import pyqrcode

url = input("enter url to generate qr code:")
qrcode = pyqrcode.create(url)
qrcode.svg("qrcode.svg",scale=5)