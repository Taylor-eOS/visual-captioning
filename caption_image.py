import base64
import io
import json
import subprocess
import time
import urllib.request
from pathlib import Path
from PIL import Image, ImageOps

LLAMA_SERVER = "/home/l/llama.cpp/llama-b12921/llama-server"
MODEL_REPO = "unsloth/Qwen3.5-9B-GGUF:Q4_K_M"
OFFLINE = False
HOST = "127.0.0.1"
PORT = 8089
CONTEXT_SIZE = 8192
LONG_EDGE = 1024
JPEG_QUALITY = 90
MAX_TOKENS = 400
STARTUP_TIMEOUT = 3600
REQUEST_TIMEOUT = 1800
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
PROMPT = "Describe this image in English in detail. Cover the content conceptually, the specific arrangement, and the emotional effect. If the image contains visible text, quote it literally in its original language. Describe only what is visible and do not use lists, headings or markdown formatting."
FOLDER = Path(__file__).resolve().parent
OUTPUT_PATH = FOLDER / "output.txt"
LOG_PATH = FOLDER / "llama-server.log"
BASE_URL = f"http://{HOST}:{PORT}"
server_process = None

def list_images():
    return sorted(path for path in FOLDER.iterdir() if path.is_file() and path.suffix.lower() in EXTENSIONS)

def start_server():
    global server_process
    command = [
        LLAMA_SERVER,
        "-hf", MODEL_REPO,
        "--host", HOST,
        "--port", str(PORT),
        "-c", str(CONTEXT_SIZE),
        "-np", "1",
        "--jinja",
        "--chat-template-kwargs", '{"enable_thinking":false}',
    ]
    if OFFLINE:
        command.append("--offline")
    try:
        with open(LOG_PATH, "w") as log:
            server_process = subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT)
    except FileNotFoundError:
        raise SystemExit(f"Could not find '{LLAMA_SERVER}'. Set LLAMA_SERVER to the full path of the binary. Download it from https://github.com/ggml-org/llama.cpp/releases")

def wait_for_server():
    print(f"Waiting for llama-server, progress is written to {LOG_PATH.name}")
    deadline = time.time() + STARTUP_TIMEOUT
    while time.time() < deadline:
        if server_process.poll() is not None:
            raise SystemExit(f"llama-server exited early, see {LOG_PATH.name}")
        try:
            with urllib.request.urlopen(f"{BASE_URL}/health", timeout=5) as response:
                if response.status == 200:
                    return
        except OSError:
            pass
        time.sleep(2)
    raise SystemExit("llama-server did not become ready in time")

def stop_server():
    if server_process is None or server_process.poll() is not None:
        return
    server_process.terminate()
    try:
        server_process.wait(timeout=15)
    except subprocess.TimeoutExpired:
        server_process.kill()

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
        image.thumbnail((LONG_EDGE, LONG_EDGE), Image.Resampling.LANCZOS)
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=JPEG_QUALITY)
    return base64.b64encode(buffer.getvalue()).decode("ascii")

def describe_image(encoded):
    payload = {
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": PROMPT},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded}"}},
            ],
        }],
        "max_tokens": MAX_TOKENS,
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
    with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
        result = json.load(response)
    return result["choices"][0]["message"]["content"] or ""

def clean_text(text):
    if "</think>" in text:
        text = text.split("</think>")[-1]
    return " ".join(text.split())

def main():
    images = list_images()
    if not images:
        print("No images found")
        return
    start_server()
    try:
        wait_for_server()
        written = 0
        with open(OUTPUT_PATH, "w", encoding="utf-8") as output:
            for index, path in enumerate(images, 1):
                print(f"[{index}/{len(images)}] {path.name}")
                try:
                    text = clean_text(describe_image(prepare_image(path)))
                    if not text:
                        raise ValueError("empty response, thinking may still be active")
                except Exception as error:
                    print(f"  skipped: {error}")
                    continue
                output.write(("\n" if written else "") + f"{path.name}\n{text}\n")
                output.flush()
                written += 1
    finally:
        stop_server()

if __name__ == "__main__":
    main()
