import streamlit as st import random

st.set_page_config( page_title="AI GAMING ASSISTANT", page_icon="🎮", layout="wide" )

st.markdown("""

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;800&family=Vazirmatn:wght@400;500;700&display=swap'); .stApp { background: #070b09; color: #ffffff; } header {visibility: hidden;} .block-container { max-width: 1100px; padding-top: 2rem; } .main-title { font-family: 'Orbitron', sans-serif; font-size: 35px; font-weight: 800; color: #39ff14; text-align: center; text-shadow: 0 0 15px #39ff1480; } .subtitle { text-align: center; color: #829187; font-size: 13px; letter-spacing: 3px; } .header-box { background: linear-gradient(135deg,#101b13,#0b110d); border: 1px solid #39ff1455; border-radius: 18px; padding: 28px; margin-bottom: 25px; box-shadow: 0 0 25px #39ff1410; } .status { color: #39ff14; text-align: center; font-size: 12px; margin-top: 15px; } div[data-testid="stChatMessage"] { background: #101912; border: 1px solid #263b2b; border-radius: 14px; padding: 14px; } .stChatInput textarea { background: #101912 !important; color: white !important; } .stButton button { background: #142518; color: #39ff14; border: 1px solid #39ff1466; border-radius: 10px; } .stButton button:hover { border-color: #39ff14; color: white; } .info-box { background: #101912; border: 1px solid #263b2b; padding: 18px; border-radius: 14px; text-align: center; } 

""", unsafe_allow_html=True)

HEADER

st.markdown("""

AI GAMING

ASSISTANT

NEXT GENERATION GAMING COMPANION

● SYSTEM ONLINE

""", unsafe_allow_html=True) 

SIDEBAR

with st.sidebar: st.markdown("## 🎮 CONTROL PANEL") st.success("SYSTEM ACTIVE") st.markdown("---") st.markdown("### AI Assistant") st.caption("Gaming Chat Interface") st.caption("Version 1.0")

if st.button("🗑️ Clear Conversation"): st.session_state.messages = [] st.rerun() 

CHAT MEMORY

if "messages" not in st.session_state: st.session_state.messages = [ { "role": "assistant", "content": "سلام گیمر! 🎮 من دستیار گیمینگ تو هستم. درباره بازی‌ها، تکنولوژی و دنیای گیم با من صحبت کن!" } ]

RESPONSE ENGINE

def ai_response(text):

text = text.lower() if any(x in text for x in ["سلام", "hello", "hi"]): return "سلام گیمر! 🎮 آماده‌ای درباره دنیای بازی‌ها صحبت کنیم؟" if any(x in text for x in ["خوبی", "حالت چطوره"]): return "من همیشه آماده‌ام! سیستم فعاله و آماده گفتگوه 😎" if any(x in text for x in ["بازی", "game", "gaming"]): return "دنیای گیمینگ پر از هیجانه! 🎮 چه سبکی دوست داری؟ اکشن، شوتر، ماجراجویی یا ورزشی؟" if "gta" in text: return "GTA یکی از محبوب‌ترین مجموعه‌های بازی دنیاست! 🚗 کدوم نسخه رو بیشتر دوست داری؟" if "minecraft" in text: return "Minecraft دنیای خلاقیته! می‌تونی تقریباً هر چیزی بسازی. ⛏️" if "football" in text or "فوتبال" in text: return "فوتبال و گیمینگ ترکیب جذابیه! ⚽ طرفدار FIFA هستی یا eFootball؟" if "cod" in text or "کالاف" in text: return "Call of Duty! 🔥 سبک شوتر رقابتی واقعاً هیجان‌انگیزه." if "neymar" in text or "نیمار" in text: return "Neymar یکی از تکنیکی‌ترین بازیکنان فوتبال مدرنه! ⚽" if "help" in text or "کمک" in text: return "حتماً! بگو در چه زمینه‌ای کمکت کنم. 🎮" if "who are you" in text or "اسمت" in text: return "من AI Gaming Assistant هستم؛ همراه دیجیتال دنیای گیمینگ! 🤖" if "bye" in text or "خداحافظ" in text: return "GG! موفق باشی گیمر! 👋" responses = [ "موضوع جالبیه! بیشتر درباره‌اش بگو. 🎮", "متوجه شدم! بیا بیشتر بررسیش کنیم.", "نکته جالبی گفتی! 🔥", "من آماده‌ام درباره این موضوع صحبت کنیم.", "می‌تونی بیشتر توضیح بدی؟" ] return random.choice(responses) 

CHAT DISPLAY

for msg in st.session_state.messages:

avatar = "👤" if msg["role"] == "user" else "🤖" with st.chat_message(msg["role"], avatar=avatar): st.markdown(msg["content"]) 

USER INPUT

prompt = st.chat_input("Message AI Gaming Assistant...")

if prompt:

st.session_state.messages.append({ "role": "user", "content": prompt }) with st.chat_message("user", avatar="👤"): st.markdown(prompt) answer = ai_response(prompt) st.session_state.messages.append({ "role": "assistant", "content": answer }) with st.chat_message("assistant", avatar="🤖"): st.markdown(answer) 

FOOTERst.markdown(""" 

AI GAMING ASSISTANT 
GAMING • TECHNOLOGY • ENTERTAINMENT 

""", unsafe_allow_html=True)