from src.telegram.bot_app.utils.kb_inl_utils import inline_keyboard_new_rows, Button


mailing_text_button = Button(text='only text', callback_data='mailing_text')
mailing_photo_button = Button(text='photo', callback_data='mailing_photo')
mailing_media_button = Button(text='media', callback_data='mailing_media')

mailing_keyboard = inline_keyboard_new_rows(mailing_text_button,
                                            mailing_photo_button,
                                            mailing_media_button
)
