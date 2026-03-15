import pathlib
import typing
import os
from dotenv import load_dotenv
#telegram library usage - login - connection - get data
import asyncio
from telethon import TelegramClient, errors
from telethon.errors import SessionPasswordNeededError, PasswordHashInvalidError
from telethon.sessions import Session
load_dotenv()

class TelegramService(TelegramClient):
	api_id = int(os.getenv('api_id'))
	api_hash = os.getenv('api_hash')
	def __init__(self, session: 'typing.Union[str, pathlib.Path, Session]', api_id=api_id, api_hash=api_hash):
		super().__init__(session, api_id, api_hash)


	async def get_user_id(self):
		# await service.start()
		return await self.get_me()

	async def get_messages(self, chat_id):
		print(chat_id)

	async def request_code(self, phone: str):
		await self.send_code_request(phone)

	async def sign_in_account(self, phone: str, code: str):
		try:
			await self.sign_in(phone=phone, code=code)
			return 'authorized'
		except SessionPasswordNeededError:
			return '2fa_needed'

	async def get_chats(self):
		return self.iter_dialogs()

async def tests():
	test = TelegramService(session="User")
	await test.start()
	chats = await test.get_chats()
	async for chat in chats:
		print(chat.name)

if __name__ == '__main__':

	asyncio.run(tests())




