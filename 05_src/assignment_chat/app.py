from assignment_chat.main import assignment_chat
import gradio as gr
from dotenv import load_dotenv
import os
from utils.logger import get_logger


_logs = get_logger(__name__)

load_dotenv('.secrets')

chat = gr.ChatInterface(
    fn=assignment_chat,
    type="messages",
    description= "A helpful travel assitant that can provide information about the weather of a designated city, airport code, and flight information.", 
    examples= ["What is the weather currently in Toronto?", "What is the airport code of the airport in Montreal?", "What time is flight CX805 scheduled to arrive?"]
)

if __name__ == "__main__":
    _logs.info('Starting Assignment Chat App...')
    chat.launch()
