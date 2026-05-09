import gradio as gr
from PIL import Image

from src.services import get_tagger_service
from src.core.config import get_config


def tag_image(image, model_repo, threshold, use_mcut):
    if image is None:
        return "", {}, {}, {}

    config = get_config()
    tagger = get_tagger_service()

    if use_mcut:
        threshold = _mcut_threshold(threshold)

    image = image.convert("RGBA") if image.mode != "RGBA" else image
    tags, _ = tagger.tag_image(image, model_repo, threshold)

    general_tags = {t.name: t.confidence for t in tags}

    general_str = ", ".join([t.name for t in tags])
    general_str = general_str.replace("(", "\\(").replace(")", "\\)")

    return general_str, {}, {}, general_tags


def _mcut_threshold(probs):
    sorted_probs = sorted(probs, reverse=True)
    difs = [sorted_probs[i] - sorted_probs[i + 1] for i in range(len(sorted_probs) - 1)]
    t = difs.index(max(difs))
    return (sorted_probs[t] + sorted_probs[t + 1]) / 2


def create_gradio_app():
    config = get_config()

    with gr.Blocks(title="WaifuDiffusion Tagger") as demo:
        gr.Markdown(value="<h1 style='text-align: center; margin-bottom: 1rem'>WaifuDiffusion Image Tagger</h1>")

        with gr.Row():
            with gr.Column(variant="panel"):
                image_input = gr.Image(type="pil", image_mode="RGBA", label="Input Image")
                model_dropdown = gr.Dropdown(
                    choices=config.AVAILABLE_MODELS,
                    value=config.DEFAULT_MODEL,
                    label="Model",
                )
                threshold_slider = gr.Slider(
                    minimum=0,
                    maximum=1,
                    step=0.05,
                    value=config.DEFAULT_THRESHOLD,
                    label="Confidence Threshold",
                )
                mcut_checkbox = gr.Checkbox(value=False, label="Use MCut threshold")
                submit_btn = gr.Button(value="Tag Image", variant="primary")

            with gr.Column(variant="panel"):
                output_string = gr.Textbox(label="Output (string)", lines=5)
                output_tags = gr.Label(label="Tags with confidence")

        submit_btn.click(
            tag_image,
            inputs=[image_input, model_dropdown, threshold_slider, mcut_checkbox],
            outputs=[output_string, gr.Label(), gr.Label(), output_tags],
        )

    return demo


if __name__ == "__main__":
    app = create_gradio_app()
    app.launch(server_name="0.0.0.0", server_port=7860)