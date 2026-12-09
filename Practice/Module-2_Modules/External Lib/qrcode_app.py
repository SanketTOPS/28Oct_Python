import qrcode

url="https://www.instagram.com/reel/DgsKokLN1JN/"

qr=qrcode.make(url)
qr.save("tops_reel.png")