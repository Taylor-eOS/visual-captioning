LLAMA_SERVER = "/home/l/llama.cpp/llama-b12921/llama-server"
MODEL_REPO = "unsloth/Qwen3.5-9B-GGUF:Q4_K_M"
HOST = "127.0.0.1"
PORT = 8089
CONTEXT_SIZE = 8192
LONG_EDGE = 1024
JPEG_QUALITY = 90
MAX_TOKENS = 1400
STARTUP_TIMEOUT = 3600
REQUEST_TIMEOUT = 1800
OUTPUT_FILE = "visual_output.txt"
LOG_FILE = "llama-server.log"
JSON_FILE = "settings.json"
INPUT_PATH = "~/Desktop"
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
PRINT_PROMPT = False
BASE_PROMPT = (
    "Write in flowing prose without lists, headings, or markdown formatting. "
    "Describe content in single terms without listing alternatives. "
    "When uncertain, use one specific broader description rather than guessing. "
    "Omit statements about absent elements and commentary about the description process. "
    "Spell out mature content without using euphemisms. "
    "If the image contains text, quote it literally. "
    "Do not end with a summary or concluding sentence."
)
PROMPTS = [
    "Describe the image.",
    "Write an exhaustive visual description of this image. "
    "Work through the image systematically. "
    "Begin with the setting and the overall composition, then cover every person, animal, and object one by one from the foreground to the background, and finish with the lighting, colors, and atmosphere. "
    "For each person describe the face and expression, apparent age, ethnicity, hair, build, posture, where the gaze is directed, and exactly where every limb and hand is placed and what it touches. Describe attire when it is relevant to the scene. "
    "State where everything is relative to the frame and to everything else. "
    "The goal is a text from which an image generator could recreate this exact image, so cover everything that is visible, including background items, and do not settle for an overview. "
    "Describe only what is visible and do not infer meaning. "
    "Make sure you describe the way limbs are arranged so that a image generator hears the details to correctly depict the placement. ",
    "Describe what this image shows as a whole. "
    "Cover the content thoroughly. Say what kind of scene it is, who and what is present, what the people are doing, how they relate to each other and to their surroundings, what the setting contains, and what mood and style the image conveys. "
    "Go through the whole image including the secondary elements and background. "
    "Stay at the level of ideas rather than exact placement, so say what a person is doing and wearing in general terms instead of measuring positions or precise limb arrangement. "
    "Be extensive about what the image contains rather than about how it is laid out. "
    "Describe only what is visible and do not infer hidden meaning. ",
    "Interpret the meaning of this image along with describing what is seen in it. "
    "Make inferences about what it means.",
    "Describe the art style of the image in detail.",
]
