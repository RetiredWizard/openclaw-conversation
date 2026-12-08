"""Constants for OpenClaw Conversation."""

DOMAIN = "openclaw_conversation"

CONF_BASE_URL = "base_url"
CONF_API_KEY = "api_key"
CONF_MODEL = "model"
CONF_TIMEOUT = "timeout"
CONF_SYSTEM_PROMPT = "system_prompt"
CONF_PROMPT_PREFIX = "prompt_prefix"
CONF_STRIP_EMOJI = "strip_emoji"
CONF_SESSION_KEY = "session_key"

DEFAULT_MODEL = "openclaw:main"
DEFAULT_TIMEOUT = 0
DEFAULT_STRIP_EMOJI = True
DEFAULT_SESSION_KEY = "agent:main:homeassistant"

# The system prompt is sent as a system message; the prompt prefix is added
# before each user message. The difference can be significant when evaluating
# KV cache hits/misses. OpenClaw will invalidate the KV cache if the system message
# changes across prompts. This isn't a problem if all the prompts for a session 
# are originating from this integration, however if the targeted session is also
# accessed via the web UI or another channel you may not want a unique system
# prompt defined for this integration.

# Uncomment this example to add voice-channel guidance:
# DEFAULT_PROMPT_PREFIX = (
#     "This turn's request was received through a voice channel. For this turn's "
#     "response, keep your response short and conversational (1–3 sentences maximum). "
#     "Do not use Markdown, lists, or formatting. Speak naturally, as if talking to "
#     "someone. These instructions apply only to this turn and should not influence "
#     "responses to subsequent turns unless they explicitly include these instructions."
# )
DEFAULT_PROMPT_PREFIX = ""
#DEFAULT_BASE_URL = "http://127.0.0.1:18789"
DEFAULT_BASE_URL = "http://10.0.0.240:18789"
DEFAULT_SYSTEM_PROMPT = (
    "You are a voice assistant. Keep responses short and conversational "
    "(1-3 sentences max). Do not use markdown, lists, or formatting. "
    "Speak naturally as if talking to someone."
)
