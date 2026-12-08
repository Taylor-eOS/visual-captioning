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
OUTPUT_FILE = "visual_output.txt"
LOG_FILE = "llama-server.log"
JSON_FILE = "settings.json"
INPUT_PATH = "~/Desktop"
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
BASE_PROMPT = (
    "Return one continuous paragraph without lists, headings, or markdown formatting. "
    "When identification is uncertain, use a specific visually supported broader description rather than guessing. "
    "Describe content in single terms without listing alternatives. "
    "Do not mention what is not present, and do not say what you did not do. "
#Try instead:    "Omit statements about absent elements and commentary about the description process. "
    "Expand the detail of the description around what is consequential for this image. "
    "Phrase your output like an image generator prompt. "
)
PROMPTS = [
    "Caption the image.",
    "Write a detailed visual description of this scenes subjects, spatial relationships, and appearances. "
    "Describe elements, how they are spatially arranged, the surrounding environment, and what combined composition this creates. "
    "Prioritize spatial relationships over incidental details by describing positions and orientation in order to give a practical description that can be used to reproduce the visual arrangement. "
    "Describe the relative arrangement of body parts precisely, including how they touch. "
    "Mention the visible appearance, facial expressions, and physical characteristics of people. "
    "Describe visible interactions of how people relate to another in context of the depicted moment. "
    "Describe only visually supported information rather than making inferences about what it implies. "
    "If the image contains text, quote it literally.",
    "Summarize the scene as a whole. "
    "Describe the broader composition, what elements and people are present, how they relate, and what is happening, instead of specific details such as physical arrangement. ",
    "Interpret the meaning of this image along with describing what is seen in it. "
    "Make inferences about what it means.",
    "Describe the art style of the image in detail.",
]
