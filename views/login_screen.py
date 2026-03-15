from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Input, Static
from textual.containers import Vertical, Container


class LoginScreen(Screen):
	CSS_PATH = 'login_screen.tcss'
	def __init__(self, view_model, on_success):
		super().__init__()
		self.password = None
		self.code = None
		self.phone = None
		self.on_success = on_success
		self.view_model = view_model


	def compose(self):
		print("LoginScreen compose called")
		with Container():
		#with Vertical():
			yield Input(id='phone', placeholder='Enter phone here', type='text')
			# yield Input(id='code', placeholder='Enter code here', type='text')
		print("LoginScreen compose called 2")

	async def on_input_submitted(self, event: Input.Submitted):
		form = self.query_one('Container')

		if event.input.id =='phone':
			self.phone = event.value
			
			await event.input.remove()
			await self.view_model.telegram_service.request_code(self.phone)
			new_input = Input(id='code', placeholder='Enter code here', type='text')
			await form.mount(new_input)
			new_input.focus()

		if event.input.id == 'code':
			self.code = event.value
			await event.input.remove()
			# await self.view_model.telegram_service.request_code(self.phone)
			# ТУту отталкиваемся от состояния возвращаемого методом sign_in_account


			result = await self.view_model.telegram_service.sign_in_account(self.phone, self.code)
			if result == 'authorized':
				await self.on_success()
			if result == '2fa_needed':
				await self.call_password_input(form=form, placeholder='Enter password here')


		if event.input.id == 'password':
			await self.password_input(event, form)


	async def password_input(self, event, form):
		self.password = event.value
		await self.view_model.telegram_service.sign_in(password=self.password)
		await self.on_success()


	async def call_password_input(self, form, placeholder):
		new_input = Input(id='password', placeholder=placeholder, type='text')
		await form.mount(new_input)
		new_input.focus()
