import logging

import gradio as gr

from loader import load_steps
from report import overall_result
from runner import run_all
from store import get_run, list_runs


def run_tests():
    steps = load_steps("steps.json")
    if steps is None:
        return [], "Could not load steps.json"
    run_all(steps)
    rows = get_run(list_runs()[0])
    return [list(row) for row in rows], overall_result(rows)


with gr.Blocks() as app:
    gr.Markdown("# Test Sequence Runner")
    button = gr.Button("Run tests")
    table = gr.Dataframe(headers=["Step", "Reading", "Min", "Max", "Status"])
    result = gr.Textbox(label="Overall result")
    button.click(run_tests, outputs=[table, result])

if __name__ == "__main__":
    logging.basicConfig(filename="runner.log", level=logging.INFO)
    app.launch()