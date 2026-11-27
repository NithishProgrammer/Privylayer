import easyocr
import cv2
import ahocorasick

# 1. SETUP AHO-CORASICK AUTOMATON
# We do this before reading the image so the "machine" is ready to go.
ind_sen = ["aadhaar" , "permanent account number card" , "pan" , "tax" , "bank"  , "visa" , "republic of india" , "passport" , "passport no" , "republic"]

A = ahocorasick.Automaton()
for word in ind_sen:
    A.add_word(word, word)
A.make_automaton()



def mask_img(image_path):
# 2. READ THE IMAGE
    reader = easyocr.Reader(['en'], gpu=True)
    image = cv2.imread(image_path)
    read_image = reader.readtext(image)
    print(read_image)



    # 3. EXTRACT ALL TEXT INTO ONE STRING
    # This takes all the little text blocks EasyOCR found and combines them
    # into one massive string so Aho-Corasick only has to scan it once.
    all_ocr_text = " ".join([text.lower() for (bbox, text, prob) in read_image])

    # 4. SEARCH FOR KEYWORDS
    keyword = False
    # The machine scans the text. If it finds even ONE match, we trigger True and break.
    for _, _ in A.iter(all_ocr_text):
        keyword = True
        break

    # 5. REDACT THE IMAGE
    if keyword:
        for (bbox, text, prob) in read_image:
            if prob > 0.5:
                (top_left, top_right, bottom_right, bottom_left) = bbox
                x_min, y_min = int(top_left[0]), int(top_left[1])
                x_max, y_max = int(bottom_right[0]), int(bottom_right[1])

                cv2.rectangle(image, (x_min, y_min), (x_max, y_max), (0, 0, 0), -1)

        cv2.imwrite(f"{image_path}_masked.jpg", image)

        