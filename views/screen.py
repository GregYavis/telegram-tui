#use textual here
from cProfile import label

from textual import events
from textual.app import App
from textual.screen import Screen
from textual.containers import Container, VerticalScroll, Horizontal, Vertical
from textual.widgets import Static, Header, Button, RadioButton, Input
from textual.widgets import Footer, Label, ListItem, ListView


class ScreenLayout(Screen):
	CSS_PATH = 'layout.tcss'
	def __init__(self, viewmodel):
		super().__init__()
		self.viewmodel = viewmodel

	def compose(self):
		yield Header()
		with Container(id='app-screen'):
			with VerticalScroll(id='chat-list'):
				chats = self.viewmodel.get_dialogs()

				items = [ListItem(Label(f'{contact}')) for contact in chats]

				yield ListView(
					*items
				)

			# def compose(self):
			# 	yield Header()
			# 	with Container(id='app-screen'):
			# 		with VerticalScroll(id='chat-list'):
			# 			for contact in range(15):
			# 				yield Button(f'Vertical layout {contact}')


			with VerticalScroll(id='chat'):
				with VerticalScroll(id='chat-history'):
					for message in range(15):
						yield Static(f'Message #{message}')


				yield Input(placeholder='Enter message here', type='text')



	def update_chat_list(self, text: str):
		container = self.query_one("#chat-list")
		container.mount(Static(text))

	async def on_mount(self):
		self.call_later(self.compose)

