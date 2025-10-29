import gradio as gr
from ui.input_process import process_input

# Create a minimal API interface
api = gr.Interface(
    fn=process_input,
    inputs=[gr.File(label="Image"), gr.Image(label="Camera"), gr.State(), gr.State()],
    outputs=[gr.Textbox(), gr.Textbox(), gr.Textbox(), gr.Textbox(), gr.State(), gr.State()],
)

api.launch()
