LLAMA_SERVER = "/home/l/llama.cpp/llama-b12921/llama-server"
MODEL_REPO = "unsloth/Qwen3.5-9B-GGUF:Q4_K_M"
HOST = "127.0.0.1"
PORT = 8089
CONTEXT_SIZE = 8192
LONG_EDGE = 1024
JPEG_QUALITY = 90
MAX_TOKENS = 1200
STARTUP_TIMEOUT = 3600
REQUEST_TIMEOUT = 1800
OUTPUT_FOLDER = "visual_output.txt"
LOG_FILE = "llama-server.log"
JSON_FILE = "settings.json"
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
BASE_PROMPT = " Write without lists, headings, or markdown formatting. Do not mention what is not present in the image, and don't say what you didn't do. Describe content in single terms without listing alternatives. Phrase appearances as fact, not uncertainties."
PROMPTS = [
    "Caption the image.",
    "Describe the content of this image in detail. Cover what visual elements it contains, the spatial arrangement of people and objects, and the overall visual composition of the image. Prioritize placement, postures, arrangement, proximity, and orientation over incidental details like clothing colors; but describe attire if it is relevant. Mention the look, facial expressions, and ethnicity of people. Make the arrangement of people or limbs in relation to another explicit in the way an image generator needs to be told to render them accurately. In short: create a full text description needed to recreate the image in an image generator prompt. Keep the description grounded in what is visible rather than making inferences. If the image contains text, quote it literally. Write without lists, headings or markdown formatting. Do not mention what is not present in the image, and don't mention what you're not doing.",
    "Describe what is in this image conceptually; not so much the specific details such as how elements are placed specifically, but more the broader content the image portrays as a whole. Don't make inferences about what it means, keep this description practical and about what is actually there. The intention is not to describe the specific arrangement of elements, but what objects and people are present, how they relate, and what the image represents in total. When elements is unclear, use just one term do describe it rather than mentinoning alternatives. But describe the image extensively.",
    "Try to extensively interpret the meaning of this image while presenting what is in it.",
    "Just describe the art style of the image in detail, not the content.",
]
PROMPT = PROMPTS[0] + BASE_PROMPT
