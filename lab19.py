import requests, json
from pprint import pprint
import random
from flask import Flask, render_template, flash, redirect
from flask_bootstrap import Bootstrap5

from google import genai
from google.genai import types

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField
from wtforms.validators import DataRequired

app = Flask(__name__)
app.config['SECRET_KEY'] = 'poggers'
bootstrap = Bootstrap5(app)



ai_prompt = """Your goal is to provide the funniest captions possible for the given image.
You are a meme account admin that is trying to appeal to humor that is popular among gen aplha
kids and want to use as much of their slang and memes possible for your captioning. Your 
area of the internet is niche, however, and there are rules that you CANNOT BREAK under any
circumstances. The rules are as follows:
1). You may only provide TWO SHORT SENTENCES for your captions
2). The captions are always on SEPARATE LINES
3). The captions must be FULLY WRITTEN and FUNNY
4). The captions must use Gen Z or Gen Aplha terms
5). You HAVE to use the name Kyle in your meme"""

params = {
    'template_id': '102156234',
    'username': 'ItsHotFudge',
    'password': 'memeguy67',
    'text0': 'you cant just turn',
    'text1': 'turn in garbage for a lab'
}

endpoint = 'https://api.imgflip.com/caption_image'
another_point = 'https://api.imgflip.com/get_memes'


try: 
    r = requests.get(endpoint, params=params)
    req2 = requests.get(another_point)
    data = r.json()
    meme_list = req2.json()
    # pprint(meme_list)
except:
    print('please try again')


names = []
for meme in meme_list['data']['memes']:
    names.append(meme['name'])

urls = []
for meme in meme_list['data']['memes']:
    urls.append(meme['url'])

# print (urls)

pic = urls[random.randint(0, len(urls))]
print (pic)

# FORM TIME

class Picture_Template(FlaskForm):
    meme_select = SelectField(
        'Meme Template', 
        choices=names, 
        validators=[DataRequired()]
        )








# REALLY COOL AND AWESOME GEMINI AI GENERATION PROMPT
def ai_meme_time(pic):
    image_path = pic
    image_bytes = requests.get(image_path).content
    image = types.Part.from_bytes(
    data=image_bytes, mime_type="image/jpeg"
    )

    client = genai.Client()

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview",
        contents=[ai_prompt, image],
    )

    lines = response.text
    meme_text = lines.split("\n")

    print(meme_text[0])
    print(meme_text[1])








    for meme in meme_list['data']['memes']:
        if meme['url'] == pic:
            id = meme['id']

    params['text0'] = meme_text[0]
    params['text1'] = meme_text[1]
    params['template_id'] = id

    try: 
        r = requests.get(endpoint, params=params)
        data1 = r.json()
    except:
        print('please try again')

    new_pic = data1['data']['url']
    print(new_pic)
    return (new_pic)

# ai_meme_time(pic)


@app.route('/', methods=('GET', 'POST'))
def index():
    pic = urls[random.randint(0, len(urls))]

    #FORM STUFF
    form = Picture_Template()
    if form.validate_on_submit():
        for meme in meme_list['data']['memes']:
            if meme['name'] == form.meme_select.data:
                pic = meme['url']
        new_pic = ai_meme_time(pic)
        return render_template('main.html', pic = new_pic, form = form, bootstrap=bootstrap)
    
        


    #GEMINI AI STUFF
    # image_path = pic
    # image_bytes = requests.get(image_path).content
    # image = types.Part.from_bytes(
    # data=image_bytes, mime_type="image/jpeg"
    # )

    # client = genai.Client()

    # response = client.models.generate_content(
    #     model="gemini-2.5-flash",
    #     contents=[ai_prompt, image],
    # )

    # lines = response.text
    # meme_text = lines.split("\n")

    # print(meme_text[0])
    # print(meme_text[1])







    # for meme in meme_list['data']['memes']:
    #     if meme['url'] == pic:
    #         id = meme['id']

    # params['text0'] = meme_text[0]
    # params['text1'] = meme_text[1]
    # params['template_id'] = id

    # try: 
    #     r = requests.get(endpoint, params=params)
    #     data1 = r.json()
    # except:
    #     print('please try again')

    # new_pic = data1['data']['url']
    # print(new_pic)

    new_pic = ai_meme_time(pic)









    return render_template('main.html', pic = new_pic, form = form, bootstrap=bootstrap)

# #Task 3:
# my_app = QApplication([])

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         vbox = QVBoxLayout()

#         my_btn = QPushButton('Get Meme')
#         my_btn.clicked.connect(self.on_click)
        
#         self.label = QLabel(self)
#         self.pic = QPixmap()

#         self.first_text = QLineEdit("Top Line...")
#         self.first_text.minimum_width = 250
#         self.second_text = QLineEdit("Bottom Line...")
#         self.second_text.minimum_width = 250

#         self.combobox = QComboBox()

#         names = []
#         for meme in meme_list['data']['memes']:
#             names.append(meme['name'])
    
#         self.combobox.add_items(names)

#         vbox.add_widget(self.first_text)
#         vbox.add_widget(self.second_text)
#         vbox.add_widget(self.combobox)
#         vbox.add_widget(self.label)
#         vbox.add_widget(my_btn)

        

#         self.set_layout(vbox)
#         self.resize(800, 600)
#         self.show()

#     def getAndSetImageFromURL(self,imageURL):
#         request = requests.get(imageURL)
#         self.pic.load_from_data(request.content)
#         self.label.pixmap = self.pic
#         # QApplication.processEvents() # uncoment if executed on loop

#     @Slot()
#     def on_click(self):

#         for meme in meme_list['data']['memes']:
#             if meme['name'] == self.combobox.current_text:
#                 id = meme['id']
        
#         params['text0'] = self.first_text.text
#         params['text1'] = self.second_text.text
#         params['template_id'] = id

#         try: 
#             r = requests.get(endpoint, params=params)
#             data = r.json()
#             pprint(data)
#         except:
#             print('please try again')

        
#         self.getAndSetImageFromURL(data['data']['url'])
#         print(data['data']['url'])

# my_win = MyWindow()

# sys.exit(my_app.exec())
