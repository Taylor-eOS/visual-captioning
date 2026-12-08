import io
import os
import json
import readline
import subprocess
import base64
import time
import urllib.request
from contextlib import contextmanager
from pathlib import Path
from PIL import Image, ImageOps
import settings

SCRIPT_FOLDER = Path(__file__).resolve().parent
INPUT_FOLDER = Path(input(f"Input folder ({settings.INPUT_PATH}): ").strip() or os.path.expanduser(settings.INPUT_PATH))
OUTPUT_PATH = SCRIPT_FOLDER / settings.OUTPUT_FILE
LOG_PATH = SCRIPT_FOLDER / settings.LOG_FILE
SETTINGS_PATH = SCRIPT_FOLDER / settings.JSON_FILE
BASE_URL = f"http://{settings.HOST}:{settings.PORT}"

def read_state():
    try:
        data = json.loads(SETTINGS_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}

def write_state(**values):
    state = read_state()
    state.update(values)
    SETTINGS_PATH.write_text(json.dumps(state, indent=4) + "\n", encoding="utf-8")

def load_settings():
    return read_state().get("OFFLINE") is True

OFFLINE = load_settings()

def end_sentence(text):
    text = text.strip()
    return text if text[-1] in ".!?" else text + "."

def build_prompt(task, amendment=""):
    parts = [end_sentence(task), end_sentence(settings.BASE_PROMPT)]
    if amendment:
        parts.append(end_sentence(amendment))
    return " ".join(parts)

def read_last_prompt_parts():
    state = read_state()
    task = state.get("TASK")
    amendment = state.get("AMENDMENT")
    if not isinstance(task, str) or not task.strip():
        task = settings.PROMPTS[0]
    if not isinstance(amendment, str):
        amendment = ""
    return task, amendment

def pick_task(last_task):
    print(f"Enter: Last task: {' '.join(last_task.split())[:80]}")
    for index, prompt in enumerate(settings.PROMPTS, 1):
        print(f"{index}: {' '.join(prompt.split())[:92]}")
    while True:
        choice = input(f"Pick task [1-{len(settings.PROMPTS)}], type custom one, Enter for last: ").strip()
        if not choice:
            return last_task
        if not choice.isdigit():
            return choice
        if 1 <= int(choice) <= len(settings.PROMPTS):
            return settings.PROMPTS[int(choice) - 1]
        print("Invalid number.")

def pick_amendment(last_amendment):
    print(f"Enter: Last amendment: {last_amendment or '(none)'}")
    choice = input("Add to the prompt, Enter for last, - for none: ").strip()
    if not choice:
        return last_amendment
    if choice == "-":
        return ""
    return choice

def pick_prompt():
    last_task, last_amendment = read_last_prompt_parts()
    task = pick_task(last_task)
    amendment = pick_amendment(last_amendment)
    settings.PROMPT = build_prompt(task, amendment)
    write_state(TASK=task, AMENDMENT=amendment)
    print(f"Using prompt: {settings.PROMPT}")

def list_images():
    return sorted(path for path in INPUT_FOLDER.iterdir() if path.is_file() and path.suffix.lower() in settings.EXTENSIONS)

def start_server():
    command = [
        settings.LLAMA_SERVER,
        "-hf", settings.MODEL_REPO,
        "--host", settings.HOST,
        "--port", str(settings.PORT),
        "-c", str(settings.CONTEXT_SIZE),
        "-np", "1",
        "--jinja",
        "--chat-template-kwargs", '{"enable_thinking":false}',
    ]
    if OFFLINE:
        command.append("--offline")
    try:
        with open(LOG_PATH, "w") as log:
            return subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT)
    except FileNotFoundError:
        raise SystemExit(f"Could not find '{settings.LLAMA_SERVER}'. Set LLAMA_SERVER in settings.py to the full path of the binary. Download it from https://github.com/ggml-org/llama.cpp/releases")

def wait_for_server(process):
    print(f"Waiting for llama-server, progress written to {LOG_PATH.name}")
    deadline = time.time() + settings.STARTUP_TIMEOUT
    while time.time() < deadline:
        if process.poll() is not None:
            raise SystemExit(f"llama-server exited early, see {LOG_PATH.name}")
        try:
            with urllib.request.urlopen(f"{BASE_URL}/health", timeout=5) as response:
                if response.status == 200:
                    return
        except OSError:
            pass
        time.sleep(2)
    raise SystemExit("llama-server did not become ready in time")

def stop_server(process):
    if process.poll() is not None:
        return
    process.terminate()
    try:
        process.wait(timeout=15)
    except subprocess.TimeoutExpired:
        process.kill()

@contextmanager
def running_server():
    process = start_server()
    try:
        wait_for_server(process)
        yield
    finally:
        stop_server(process)

def prepare_image(path):
    with Image.open(path) as source:
        image = ImageOps.exif_transpose(source)
        if image.mode in ("RGBA", "LA", "P"):
            image = image.convert("RGBA")
            background = Image.new("RGB", image.size, "white")
            background.paste(image, mask=image.getchannel("A"))
            image = background
        else:
            image = image.convert("RGB")
        image.thumbnail((settings.LONG_EDGE, settings.LONG_EDGE), Image.Resampling.LANCZOS)
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=settings.JPEG_QUALITY)
    return base64.b64encode(buffer.getvalue()).decode("ascii")

def describe_image(encoded):
    payload = {
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": settings.PROMPT},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded}"}},
            ],
        }],
        "max_tokens": settings.MAX_TOKENS,
        "temperature": 0.5,
        "top_p": 0.8,
        "top_k": 20,
        "chat_template_kwargs": {"enable_thinking": False},
    }
    request = urllib.request.Request(
        f"{BASE_URL}/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=settings.REQUEST_TIMEOUT) as response:
        result = json.load(response)
    return result["choices"][0]["message"]["content"] or ""

def clean_text(text):
    if "</think>" in text:
        text = text.split("</think>")[-1]
    return " ".join(text.split())

def main():
    print(f"Offline mode: {OFFLINE}")
    images = list_images()
    if not images:
        print("No images found")
        return
    pick_prompt()
    with running_server():
        if not OFFLINE:
            write_state(OFFLINE=True)
        written = 0
        with open(OUTPUT_PATH, "w", encoding="utf-8") as output:
            for index, path in enumerate(images, 1):
                print(f"[{index}/{len(images)}] {path.name}")
                try:
                    text = clean_text(describe_image(prepare_image(path)))
                    if not text:
                        raise ValueError("Empty response, thinking may still be active")
                except Exception as error:
                    print(f"  skipped: {error}")
                    continue
                print(text)
                output.write(("\n" if written else "") + f"{path.name}\n{text}\n")
                output.flush()
                written += 1

if __name__ == "__main__":
    main()
