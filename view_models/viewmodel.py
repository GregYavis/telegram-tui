# save current state of display - we in the chat or we use chatlist for example
# тут состояние для экрана
from pyexpat.errors import messages

from models.chat import Chat
from models.message import Message
from datetime import datetime

class ChatViewModel:
	def __init__(self, telegram_service):
		self.telegram_service = telegram_service
		self.chat = Chat

		self._listeners = []

	async def load_chat(self, chat_id: int, title: str):
		self.chat = Chat(chat_id, title)
		messages = await self.telegram_service.get_messages(chat_id)

		for message in messages:
			self.chat.add_message(
				Message(sender=message.sender_id,
						text=message.text,
						timestamp=message.date
						)
			)

	async def sign_in(self, password):
		await self.telegram_service.sig_in(password=password)

	def get_dialogs(self):
		return self.telegram_service.get_chats()

	async def initialize(self):
		chats = await self.telegram_service.get_chats()
