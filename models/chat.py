# chat class without UI from textual
from typing import List

from models.message import Message

class Chat:
	def __init__(self, chat_id: int, title: str):
		self.chat_id = chat_id
		self.title = title
		self.messages: List[Message] = []

	def add_message(self, message: Message):
		self.messages.append(message)