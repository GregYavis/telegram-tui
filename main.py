
# entry point

import asyncio

from services.telegram import TelegramService
from view_models.viewmodel import ChatViewModel
from views.login_screen import LoginScreen
from views.screen import ScreenLayout
from views.app import TelegramApp
from textual.app import App

async def main():
	#run telegram service
	#run chat model viwe
	# run app from views
	#await app.run_async()
	telegram_service  = TelegramService(session="User")
	await telegram_service.connect()
	view_model = ChatViewModel(telegram_service)
	app = TelegramApp(view_model)  # here we передаем viewmodel


	# await open_app()

	# user = await view_model.telegram_service.get_user_id()
	# print(user)
	await app.run_async()

if __name__ == '__main__':

	asyncio.run(main())