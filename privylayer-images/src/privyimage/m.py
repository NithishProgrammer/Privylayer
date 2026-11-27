from rapidocr import RapidOCR

engine = RapidOCR()

img_url = "aadhaar.jpg"
result = engine(img_url)
print(result)

result.vis("vis_result.jpg")