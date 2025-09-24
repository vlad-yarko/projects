from src.telegram.bot_app.utils.main_utils import MessageResponse
from src.telegram.bot_app.messages.special_text import *


class SpecialMessageResponse(MessageResponse):
    async def quit_hand_response(self) -> None:
        current_state = await self.state.get_state()
        if current_state is not None:
            await self.state.clear()
            await self.message.answer(quit_text.render())
            return
        await self.message.answer(quit_error_text.render())
