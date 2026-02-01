import qrcode
from PIL import Image
qr=qrcode.QRCode(
    version=1,error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=8
)
qr.add_data("https://www.linkedin.com/in/bhartendu-jha-797807148/")    
qr.make(fit=True)
img=qr.make_image(fill="blank",back_color="orange")
img.save("Bhartendu_Jha_LinkedIn1_QR.png")