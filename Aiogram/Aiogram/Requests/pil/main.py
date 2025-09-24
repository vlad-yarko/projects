from requests import get
from PIL import Image
import io

response = get(url='https://yesno.wtf/api')
gif_url = response.json()['image']
gif_response = get(gif_url, stream=True)
gif = Image.open(io.BytesIO(gif_response.content))
gif.save(r"C:\Projects\Aiogram\Aiogram\Requests\pil\my_gif", format='GIF')