# here is import from screen
from textual.app import App

from view_models.viewmodel import ChatViewModel
from views.login_screen import LoginScreen
from views.screen import ScreenLayout

class TelegramApp(App):
	def __init__(self, view_model):
		super().__init__()
		self.view_model = view_model

	async def open_app(self):
		view_model = ChatViewModel(self.view_model.telegram_service)
		await self.push_screen(ScreenLayout(view_model))

	async def on_mount(self):
		self.call_later(self.compose)
		if not await self.view_model.telegram_service.is_user_authorized():
			await self.push_screen(LoginScreen(self.view_model, self.open_app))
		else:
			await self.push_screen(ScreenLayout(self.view_model))

	#if disconnected - compose login widget
	# if not disconnected - load chat