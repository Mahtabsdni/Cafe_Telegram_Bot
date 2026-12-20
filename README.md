## Cafe Telegram Bot

A Telegram bot built with Python that allows users to explore cafe products and view product information through an interactive interface.

### About the Project

This project is a cafe management and product browsing bot. It uses FastAPI to provide product data, SQLite to store information, and Telegram Bot API to interact with users.

Users can browse available products, select a product, and view its details along with an image.

### Features

* Display all available cafe products.
* Show products using inline keyboard buttons.
* View detailed product information.
* Display product images with captions.
* Search for products by name through the API.
* Access contact information.
* View information about the cafe bot.
* Navigate through the bot menu.

### Product Information

Each product contains:

* Product ID
* Product name
* Price
* Category
* Stock
* Image

### Technologies Used

* Python
* FastAPI
* FastAPI Offline
* SQLite
* PyTelegramBotAPI
* Requests

### Installation

Install the required libraries:
```bash
pip install fastapi-offline pyTelegramBotAPI requests
```
### Configuration

Create a file named base.py and add your Telegram bot token:
```bash
TOKEN = "YOUR_BOT_TOKEN"
```
### How to Run

First, run the FastAPI application.

Then, run the Telegram bot:
```bash
python telegram_bot.py
```
Make sure the API is running at:
```bash
http://127.0.0.1:8000
```
### Bot Commands

* **/start** - Start the bot.
* **/products** - Display all available products.
* **/menu** - Open the main menu.
* **/help** - Show the help response.
* **/support** - Show the support response.

### Main Menu

* **Call Us** : Display contact information.
* **About Us** : Show information about the bot.
* **Back** : Return from the menu.

### Project Structure
```Plaint text
Cafe_Telegram_Bot/
│
├── SRC/
│   ├── app_api.py
│   ├── app_rqst.py
│   ├── telegram_bot.py
│   ├── database.py
│   └── base.py
│
├── Cafe.db
├── requirements.txt
└── .gitignore
```
