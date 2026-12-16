LLAMA_SERVER = "/home/l/llama.cpp/build/bin/llama-server"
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
    "Describe only what is visible and do not infer hidden meaning.",

    "Describe the visible contents of the image and interpret its underlying meaning, message, or intended expression. "
    "Analyze the relationships between depicted elements, their context, symbolism, visual emphasis, and emotional or conceptual implications. "
    "Consider what the image communicates beyond its literal subject matter, including possible themes, narratives, cultural references, metaphors, or implied situations. "
    "Distinguish directly observable details from interpretations and acknowledge ambiguity where multiple readings are plausible.",

    "Analyze and describe the image's visual art style in detail. "
    "Identify its artistic medium, visual tradition, genre, and stylistic influences where recognizable. "
    "Examine characteristics such as rendering technique, linework, brushwork, shapes, textures, color palette, lighting, shading, composition, perspective, proportions, and degree of realism or abstraction. "
    "Describe the distinctive stylistic choices that define its visual appearance, rather than merely naming a broad art category.",

    "Analyze the person's visible appearance and produce a concise, highly discriminative image-generation prompt that preserves the actual visual identity. Prioritize overall visual identity. "
    "Start with the broad visual archetype: apparent regional or ethnic appearance as a visual impression, characteristic coloring, hair type and color, age range, and distinctive combination of features. "
    "Use meaningful descriptors or other relevant visual categories. "
    "Then describe the facial characteristics that distinguish this person from others with a similar general appearance. "
    "Focus on face shape, facial proportions, eye shape and color, eyebrow structure, nose shape, mouth, cheekbones, jawline, chin, skin tone and distinctive irregularities. "
    "Include features that contribute meaningfully to recognition. "
    "Preserve the relationship between features and the overall facial impression. "
    "Use concrete descriptions rather than generic beauty terminology or excessive anatomical measurements. "
    "Distinguish permanent physical characteristics from makeup, expression, lighting and photographic effects. "
    "Do not invent invisible features or infer actual nationality, ancestry or personality. "
    "The result must be a compact but information-rich image-generation prompt. "
    "Prioritize recognizable visual resemblance and the correct overall population-level appearance over exhaustive anatomical detail. "
    "Avoid generic descriptions that could apply to thousands of unrelated faces.",
]
