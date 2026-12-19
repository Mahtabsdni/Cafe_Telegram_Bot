import telebot
import base
import app_rqst


bot = telebot.TeleBot(base.TOKEN)
print("Bot created...")


@bot.message_handler(commands=["start"])
def say_hello(message):
    bot.send_message(message.chat.id, text="Welcome to my bot")
    
    
        
@bot.message_handler(commands=["help", "support"])    
def support(message):
    bot.reply_to(message, text="It's not our problem it's yours")    
    

#show products name
@bot.message_handler(commands=["products"])
def show_products(message):
    
    products = app_rqst.get_all()
    
    if products == "Error":
        bot.send_message(message.chat.id, "Error connecting to api!")
        return
    
    if len(products) == 0:
        bot.send_message(message.chat.id, "No products found!")
        return
    
    markup = telebot.types.InlineKeyboardMarkup(row_width=2)
    for product in products:
        
        product_id = product[0]
        name = product[1] 
        
        btn = telebot.types.InlineKeyboardButton(
            text=name, 
            callback_data=f"product_{product_id}"
        )           

        markup.add(btn)
        
    bot.send_message(
        message.chat.id, 
        text="choose a product:", 
        reply_markup=markup
    )    
    
    
@bot.callback_query_handler(func=lambda call: call.data.startswith("product_"))
def show_product_info(call):
    
    product_id = call.data.split("_")[1]
    
    product = app_rqst.get_product_by_id(product_id)
    
    if product == "product not found":
        bot.answer_callback_query(call.id, "product not found!")
        return
    
    if product == "Error":
        bot.answer_callback_query(call.id, "Error connecting to API!")
        return
    
    name = product[1]
    price = product[2]
    category = product[3]
    stock = product[4]
    image = product[5]
    
    text = f'''
Product Name: {name}
Price: {price}
category: {category}
stock: {stock}
    '''
    
    with open(image, "rb") as photo:
        bot.send_photo(
            call.message.chat.id, 
            photo, 
            caption=text
        )
    
    bot.answer_callback_query(call.id)
        
    
@bot.message_handler(commands=["menu"]) 
def show_menu(message):
    markup = telebot.types.ReplyKeyboardMarkup(row_width=2) 
    btn1 = telebot.types.KeyboardButton(text="call us")
    btn2 = telebot.types.KeyboardButton(text="about us")
    btn3 = telebot.types.KeyboardButton(text="back")
    markup.add(btn1, btn2, btn3)
    
    bot.send_message(message.chat.id, text="Choose an option", reply_markup=markup)
    
    

@bot.message_handler(func=lambda message : True)
def response_menu(message):
    if message.text == "call us":
        #print(message)
        email = "support@info.com"
        mobile = "0991515648"
        info = f"email : {email} / mobile : {mobile}"
        bot.send_message(message.chat.id, text=info)
        
        
    elif message.text == "about us":
        bot.send_message(message.chat.id, text="This bot created by Mahtab")
    
    
    elif message.text == "back":
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, text="Back to menu", reply_markup=markup)
             
      
if __name__ == "__main__":
    bot.infinity_polling()    