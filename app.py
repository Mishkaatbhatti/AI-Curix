import gradio as gr
from ui.input_page import input_page
from styles import CSS

demo = input_page(CSS)
demo.launch()