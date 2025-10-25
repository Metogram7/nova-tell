import os
import json
import random
import re
import asyncio
import requests
import tempfile
import uuid
import threading
from datetime import datetime
from urllib.parse import quote_plus
from collections import Counter
from difflib import SequenceMatcher
from typing import Optional, List, Tuple, Dict, Any, Awaitable
from bs4 import BeautifulSoup
from googlesearch import search as google_search_scraper
import os
import asyncio
import atexit
import tempfile
import re
from gtts import gTTS
from telegram import Update, Bot, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ContextTypes
import os
import asyncio
import json
import signal
import tempfile
import re
from gtts import gTTS
from telegram import Update, Bot, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ContextTypes
from telegram import Update, Bot
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import atexit
from gtts import gTTS
from playsound import playsound
import pyttsx3
import pygame
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from PIL import ImageGrab

# Yeni eklenen eksikler
import nest_asyncio
from ctypes import POINTER, cast
import cv2
import aiohttp
import subprocess

# opsiyonel, eğer kullanacaksan:
# import wikipedia

engine = pyttsx3.init()

hatirlatmalar_global = []
cevap = None


# opsiyonel, eğer kullanacaksan:
# import cv2
# import subprocess
# import wikipedia

engine = pyttsx3.init()

hatirlatmalar_global = []
cevap = None

user_hafiza = {}

async def mesaj(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cevap = "Merhaba ben Nova!"
    await update.message.reply_text(cevap)

    from gtts import gTTS
    tts = gTTS(text=cevap, lang="tr")
    tts.save("nova_yeni_ses.mp3")
    with open("nova_yeni_ses.mp3", "rb") as ses:
        await update.message.reply_voice(voice=ses)

nest_asyncio.apply()

OWNER_ID = 6515521531

TOKEN = "8252784018:AAFJgEYTThjUSG2cbMh0XUuQcAFWGCpRuFM"

# ==============================
# HAFIZA ve DURUM (kullanıcıya göre)
# ==============================
def hafiza_yukle(user_id):
    filename = f"memory_{user_id}.json"
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"isim": None, "renk": None, "awaiting": None, "ogrenilen": {}}

def hafiza_kaydet(user_id, veri):
    with open(f"memory_{user_id}.json", "w", encoding="utf-8") as f:
        json.dump(veri, f, indent=4, ensure_ascii=False)

# --- Düşünme modu ve öğrenme ---



def kullanici_ekle(user_id):
    try:
        with open("users.json", "r", encoding="utf-8") as f:
            users = json.load(f)
    except FileNotFoundError:
        users = []
    if user_id not in users:
        users.append(user_id)
        with open("users.json", "w", encoding="utf-8") as f:
            json.dump(users, f, ensure_ascii=False, indent=2)

# ==============================
# SABİT CEVAPLAR
# ==============================
neyapabilirsin = [
    "Web araması yapabilirim.",
    "Saat söyleyebilirim.",
    "Moralini yükseltebilirim.",
    "Şaka yapabilirim.",
    "Rastgele sayı verebilirim.",
    "Küçük oyunlar oynayabiliriz."
]
kiminasistanısın = ["Senin asistanınım, dostum!", "Tabii ki senin!"]
nova_short = ["Buradayım.", "Efendim?", "Ne oldu?"]
anlamama = ["Bunu anlayamadım.", "Tekrar eder misin?", "Ne demek istediğini çözemedim."]
jokes = [
    "İki bilgisayar karşılaşmış. Biri demiş ki: ‘Sende virüs var mı?’ Öteki: ‘Hayır, ben Mac’im!’",
    "Programcı sabaha kadar kod yazmış. Sabah kalkmış: ‘Ne sabahı ya, daha hiç uyumadım ki!’",
    "Adamın biri güneşte yanmış, ayda da düz.",
    "çok çirkinsin!!! çok kötü birisin \n('BUDA ŞAKAYDI ❤️❤️❤️❤️❤️❤️')"
    "İki bilgisayar karşılaşmış. Biri demiş ki: ‘Sende virüs var mı?’ Öteki cevaplamış: ‘Hayır, ben Mac’im!’",
    "Programcı sabaha kadar kod yazmış. Sabah kalkmış: ‘Ne sabahı ya, daha hiç uyumadım ki!’",
    "salatalık",
    "kalın domates kafa",
    "şişko patates",
    "çok çirkinsin , , buda şakaydı ",
    "o kadar soğuk espiri yaptım ki yazılımım dondu, beni yazan metehan duymasın, hemen bana şomune yak.",
    "Masada hangi örtü kullanılmaz? - Bitki örtüsü",
    "Üzüm üzüme bakarak kararıyorsa ilk üzüm nasıl kararır? - Ön kamerayla",
    "İshal olmuş böcek nasıl anılır? - Cırcır böceği",
    "Tuvaletteki 10’a ne denir? - Sif’on",
    "Küçük su birikintisine ne denir? - Sucuk",
    "Sandalye boş mu? - Hayır, arçelik",
    "Keklik askere gitmiş, ne olmuş? - Er-keklik",
    "En güzel yemek yapan Ceren hangisi? - Ten’ceren",
    "Patik giymek istemeyen bebeğe ne denir? - Anti’patik",
    "Kırmızı giyen erkeğe ne denir? - Al’bay",
    "Pişmemiş burgere ne denir? - Ham’burger",
    "Antik kentte nasıl rüzgar eser? - Tarihi eser",
    "Erkek ata ne denir? - Bay’at",
    "Herkesin önünde şapka çıkardığı kişi kimdir? - Berber",
    "Kirpiler nasıl uyur? - Diken üstünde",
    "Kurbağalar neden mayo giymez? - Zıpladıklarında çıkar diye",
    "En temiz böcek hangisidir? - Hamamböceği",
    "Hangi kaba su konmaz? - Ayakkabı",
    "Koala koalaya ne demiş? - Ben kaçayım, sen koala",
]
motivasyon = [
    "Asla pes etme, başarı yakında!",
    "Sen çok şey başarabilirsin!",
    "Bugün harika bir gün olacak.",
    "Her hata yeni bir ders demek.",
    "Başarı, sabır ve azimle gelir.",
    "Hayallerine inan, çünk onlar seni geleceğine taşır.",
    "Bugün yaptığın şey yarının temelini oluşturur.",
    "Başarı, asla pes etmeyenlerindir.",
    "Her düşüş bir ders, her kalkış bir zaferdir.",
    "Kendi hikayenin kahramanı ol.",
    "Başarı, hazırlık ve fırsatın kesistiği yerdedir.",
    "Büyük başarılar, küçük ama tutarlı adımlarla gelir.",
    "Yol uzun olabilir, ama her adım seni zirveye taşır.",
    "Düşüncelerine dikkat et, çünk onlar senin geleceğindir",
    "Küçük bir adım bile büyük değişiklikler yaratabilir.",
    "Hata yapmaktan korkma, çünk onlar başarının anahtarlıdır.",
    "Düşüncelerini değiştir, hayatın değişsin.",
    "Her sabah yeni bir başlangıçtır.",
    "En karanlık anların arkasında ışık vardır.",
    "Bir fikrin varsa, ona inan ve peşinden git.",
    "Hayallerini gerçekleştirmek için bugün bir adım at.",
    "Korkuların seni durdurmasına izin verme.",
    "Zorluklar, başarının habercisidir.",
    "Hayatta ne kadar ileri gideceğin, cesaretine bağlıdır.",
    "Pozitif bir zihin, pozitif bir hayat yaratır.",
    "Hayatta en önemli şey, kendi şansını yaratmaktır.",
    "Her yeni gün, yeni bir fırsat getirir.",
    "Gülümsemek, en güzel enerjidir.",
    "Hayat, sen ne düşünüyorsan onu sana geri verir.",
    "Kendine inan; bu, başarının yarısıdır.",
    "Zorluklar seni daha güçlü yapar.",
    "Her düşüş, kalkmak için bir fırsattır.",
    "Küçük mutluluklar, büyük mutlulukları getirir.",
    "Hayatın her anı bir hediyedir.",
    "Yapamazsın diyenlere inat, yap!",
    "Hayal etmekten asla vazgeçme.",
    "Sen başarırsan, herkes sustuğunda kazanırsın.",
    "Hedefine odaklan, gerisi kendiliğinden gelir.",
    "Engeller, başarı yolunda sadece bir merdivendir.",
    "Kıçıktüm ama şimdi buradayım; herşey mümkün.",
    "Kendi potansiyelini keşfetmeden asla pes etme.",
    "Hiçbir zafer, savaşmadan kazanılmaz.",
    "Sen yeter ki iste; imkansız diye bir şey yoktur.",
    "İnanırsan, yaparsın!",
    "Sen Aklına Koyduğun Herşeyi Başarırsın, Çünkü, Senin İnanılmaz Bir Gücün Var Ve Sevginde Var 🤣",

]
# ==============================
# EMOJI SÖZLÜĞÜ
# ==============================
emoji_sozlugu = {
    "😀": "gülen yüz",
    "😂": "gülüp ağlayan yüz",
    "❤️": "kırmızı kalp",
    "👍": "başparmak yukarı",
    "😢": "üzgün yüz",
    "😎": "güneş gözlüklü yüz",
    "🔥": "ateş",
    "🥳": "parti yüzü"
}

# ==============================
# YARDIMCI FONKSİYONLAR
# ==============================
def safe_choice(seq, default=""):
    try:
        return random.choice(seq)
    except Exception:
        return default

def kisa_tarih():
    return datetime.now().strftime("%d %B %Y, %H:%M")

# ==============================
# ANA CEVAPLAMA FONKSİYONU
# ==============================



# ----------------------
# Ses Kontrol Fonksiyonları
# ----------------------
def ses_getir():
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    return volume

def ses_ac():
    vol = ses_getir()
    vol.SetMasterVolumeLevelScalar(1.0, None)

def ses_kapa():
    vol = ses_getir()
    vol.SetMasterVolumeLevelScalar(0.0, None)

def ses_azalt():
    vol = ses_getir()
    current = vol.GetMasterVolumeLevelScalar()
    vol.SetMasterVolumeLevelScalar(max(0, current - 0.1), None)

def ses_arttir():
    vol = ses_getir()
    current = vol.GetMasterVolumeLevelScalar()
    vol.SetMasterVolumeLevelScalar(min(1, current + 0.1), None)

# ----------------------
# Fotoğraf çekme
# ----------------------
def fotograf_cek(dosya_adi="foto.jpg"):
    try:
        cam = cv2.VideoCapture(0)
        ret, frame = cam.read()
        if ret:
            frame = cv2.convertScaleAbs(frame, alpha=1.3, beta=40)
            cv2.imwrite(dosya_adi, frame)
            cam.release()
            return dosya_adi
        cam.release()
        return None
    except Exception as e:
        print("Fotoğraf çekilemedi:", e)
        return None

# ----------------------
# Ekran görüntüsü
# ----------------------
def ekran_goruntusu_al(dosya_adi="ekran.png"):
    try:
        img = ImageGrab.grab()
        img.save(dosya_adi)
        return dosya_adi
    except Exception as e:
        print("Ekran görüntüsü alınamadı:", e)
        return None
    


cevap = None

# --- Web Kazıma Fonksiyonu ---


gemma_cache: Dict[str, str] = {}

# --- Nova AI ---
async def gemma_cevap(user_mesaj: str) -> str:
    """
    Google Gemini (Gemma/Gemini API) kullanarak yanıt üretir.
    Zaman aşımı süresi 30 saniyeye çıkarılmıştır.
    """
    # Eğer önceden sorulmuşsa cache'ten dön
    if user_mesaj in gemma_cache:
        return gemma_cache[user_mesaj]

    # ⚠️ Güvenliğiniz için API anahtarını ortam değişkenlerinden çekin.
    # Lütfen 'AIzaSyBfzoyaMSbSN7PV1cIhhKIuZi22ZY6bhP8' yerine kendi anahtarınızı buraya yazınız
    # veya os.getenv('GEMINI_API_KEY') kullanınız.
    GEMINI_API_KEY = "AIzaSyBfzoyaMSbSN7PV1cIhhKIuZi22ZY6bhP8" 
    
    # Hızlı ve genellikle daha az zaman aşımı hatası veren bir model seçildi
    MODEL_NAME = "gemini-2.5-flash"
    GEMINI_API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent"

    # API Anahtarı eksikse uyarı ver
    if "LÜTFEN_KENDİ_GERÇEK_API_ANAHTARINIZI_BURAYA_YAZIN" in GEMINI_API_KEY:
        return "⚠️ API Anahtarı eksik veya hatalı. Lütfen anahtarınızı güncelleyin."

    async with aiohttp.ClientSession() as session:
        payload = {
            "contents": [{"parts": [{"text": user_mesaj}]}]
        }
        headers = {
            "Content-Type": "application/json",
            # Google API'sinde x-goog-api-key kullanılır
            "x-goog-api-key": GEMINI_API_KEY
        }
        try:
            # 💡 ZAMAN AŞIMI SÜRESİ 10'DAN 30 SANİYEYE ÇIKARILDI
            async with session.post(GEMINI_API_URL, json=payload, headers=headers, timeout=60) as response:
                
                # HTTP durum kodunu kontrol et
                if response.status != 200:
                    error_text = await response.text()
                    return f"⚠️ Gemma/Gemini yanıt veremedi (HTTP {response.status}). Detay: {error_text[:100]}..."
                
                data = await response.json()

                # Yanıtın boş olup olmadığını veya hatalı olup olmadığını kontrol et
                if not data.get("candidates") or not data["candidates"][0]["content"]["parts"][0].get("text"):
                     # Eğer içerik kısıtlandıysa, kısıtlama nedenini döndür
                    if data.get("candidates") and data["candidates"][0].get("finishReason") == "SAFETY":
                        return "⚠️ Yanıt güvenlik politikaları nedeniyle kısıtlandı."
                    return "⚠️ Gemma/Gemini beklenmedik bir yanıt döndürdü (içerik boş)."
                    
                text = data["candidates"][0]["content"]["parts"][0]["text"]
                
                gemma_cache[user_mesaj] = text  # Cache'e kaydet
                return text
                
        except asyncio.TimeoutError:
            # Zaman aşımı hatasını daha spesifik döndür
            return "⚠️ Gemma/Gemini yanıt vermedi (30 saniye zaman aşımı)."
        except Exception as e:
            # Diğer olası hataları yakala
            return f"⚠️ Gemma/Gemini bağlantı hatası: {e}"
# ---- Nova Düşünme Modu ----

# Ana Nova cevap fonksiyonu
async def nova_cevap(komut: str, hafiza: dict, user_id: int) -> str:
    """
    Nova cevabı oluşturur.
    Eğer Nova bulamazsa Gemma API'sine bağlanır.
    """
    low = komut.strip().lower()

    # Emoji kontrol
    for em, anlam in emoji_sozlugu.items():
        if em in komut:
            return f"Bu emoji: {anlam} {em}"

    # Awaiting durumları
    awaiting = hafiza.get("awaiting")
    if awaiting == "ask_name":
        isim = komut.strip().title()
        hafiza["isim"] = isim
        hafiza["awaiting"] = None
        return f"Memnun oldum {isim}!"

    if awaiting == "ask_mood":
        hafiza["awaiting"] = None
        return safe_choice([
            "İstersen moral verici şeyler söyleyebilirim.",
            "Üzgün hissettiğini görünce üzüldüm. İstersen şaka yapayım mı?"
        ])



    
    if "nova" in low or "hey" in low:
        return safe_choice([
        "Efendim! 😎",
        "Evet, benim! 🤖",
        "Ne oldu? 🧐",
        "Ben Nova, her zaman sana yardım etmek için buradayım! 💡",
        "Efendim canım 💞✨",
        "Merhaba! 🌟 Sana nasıl yardımcı olabilirim?"
        ])

    if "adın ne" in low:
        return "👋 Merhaba! Ben **Nova** 🤖\nŞu anda bir **yapay zekâyım** ve **4. sürümümdeyim** (NoVa AI V4).\n🧠 Beni **Metehan Akkaya** geliştirdi!\n💬 Sana her zaman yardım etmek için buradayım.\n⚙️ Ancak hâlâ **geliştirme aşamasında** olduğum için her zaman **açık kalamayabilirim**.\n ❓ bana adını söylemek istermisin! (benim adım ... yaz)" 
        


    if "renk" in low:
        renk = low.replace("renk", "").strip() or None
        if renk:
            hafiza["renk"] = renk
            return f"Tamam, not aldım: en sevdiğin renk {renk}."
        return "En sevdiğin renk nedir? (ör: 'en sevdiğim renk mavi')"
    
    if "hatırlatıcı ekle" in low or "hatırlatıcı" in low:
        return f"Mağalesef {hafiza['isim']}🥺 bu hatalı, düzelicek!🫡" if hafiza.get("isim") else "mağalesef !🥺 bu hatalı ve yakında düzelicek🫡"

    if "benim adım" in low:
        isim = komut.lower().split("benim adım", 1)[-1].strip().title()
        if isim:
            hafiza["isim"] = isim
            return f"Memnun oldum {isim}, ben Nova. Sana nasıl hitap edeyim?"
        else:
            hafiza["awaiting"] = "ask_name"
            return "Adını söylemedin — ismini yazarsan kaydederim."

    
    if "kimsin" in low:
        return (
            "✨ Hey! Ben Nova 🧠\n"
            "Adım Latince 'yeni' anlamına geliyor 🌟 ve gökyüzünde aniden parlayan bir yıldız demek! 🌌\n"
            "ben bir yapay zekâyım elimden geleni yaparım 🤖💬\n" \
            "cevapımı 2-3 saniye beklemen gereke bilir. bu senin söyleyeceğin soruya göre değişir.  \n"
            "Bana adını söyleyebilirsin 🪪 ('Benim adım ...' de yeter 😄)\n"
            "Copilot, KumruAI ve Grok güzel ama ben bir seviye üstteyim 😎\nyetkilim tarafından denendi ve benim çoğu yapay zekadan daha iyi olduğum kanıtlandı 😚\n ben google geminin ve chatGPT ile yarışa bilirim 🏁.\n\n "
            "Benimle neler yapabilirsin:\n"
            "🔍 Araştırma yapabilirim\n"
            "😂 Şaka yapabilirim\n"
            "💪 Motive edebilirim\n"
            "🎲 Zar veya rastgele sayı atabilirim\n"
            "🕒 Saat söyleyebilirim\n"
            "❓ Her konuda soru sorabilirsin 😉\n\n"
            "⚠️ Hâlâ gelişim aşamasındayım 🛠️ ama yakında hep yanında olacağım 💛\n"
            "Hadi başlayalım! 🚀\n "
        )



    if "benim ismim neydi" in low or "adımı hatırla" in low:
        return f"Senin adın {hafiza['isim']}" if hafiza.get("isim") else "Adını daha önce söylemedin."


    if "kimin asistanısın" in low:
        return safe_choice(kiminasistanısın)

    if "şaka yap" in low or "saka yap" in low or "beni güldür" in low:
        return safe_choice(jokes) + " 😂"

    if "merhaba" in low or "selam" in low:
        p = safe_choice([
        f"Merhaba {hafiza['isim']}! 🌟 Bugün nasılsın? ❤️😍" if hafiza.get("isim") else "Merhaba! 🌸 Bugün nasılsın, keyfin nasıl? 💕",
        "Selam! 😄 Bugün nasılsın, her şey yolunda mı?",
        "Hoş geldin! 🎉 Günün nasıl geçiyor?",
        "Hey! 😎 Bugün enerjin nasıl?",
        "Merhaba! 🥰 Sana yardımcı olmak için buradayım, keyfin yerinde mi?"
    ])

        if random.random() < 0.45:
            p += " " 
        return p

    if "nasılsın" in low or "ne yapıyorsun" in low:
        return safe_choice([
        "İyiyim, teşekkürler! 😄 Sen nasılsın?",
        "Gayet iyiyim! 🌟 Bugün senin günün nasıl geçiyor?",
        "Harikayım! 🎉 Sen ne yapıyorsun şu an?",
        "Enerjim yüksek! ⚡ Senin enerjin nasıl?",
        "Keyifler yerinde! 😎 Senin günün nasıl gidiyor?"
    ])

    if "saat kaç" in low:
        return f"🕒 Şu an saat {datetime.now().strftime('%H:%M')}."

    if "bugün günlerden ne" in low or "bugün gün" in low:
        return f"📅 Bugün {datetime.now().strftime('%A, %d %B %Y')}."

    # 🔁 Eğer hiçbir şey eşleşmediyse gemmaya bağlan 
    try:
        cevap = await gemma_cevap(komut)
        return cevap
    except Exception as e:
        print(f"[HATA - nova_cevap Gemma API]: {e}")
        return None


async def hatirlatma_loop(bot):
    while True:
        now = datetime.now()
        for h in hatirlatmalar_global[:]:
            tarih_saat = datetime.strptime(h["tarih_saat"], "%d.%m.%Y %H:%M")
            if now >= tarih_saat:
                await bot.send_message(chat_id=h["user_id"], text=f"⏰ Hatırlatma: {h['mesaj']}")
                hatirlatmalar_global.remove(h)
        await asyncio.sleep(30)

# ==============================
# TELEGRAM HANDLER
# ==============================
# Mesaj handler içinde ekle


OWNER_ID = 6515521531
TOKEN = "8252784018:AAFJgEYTThjUSG2cbMh0XUuQcAFWGCpRuFM"



# ----------------------
# Ses Kontrol Fonksiyonları
# ----------------------
def ses_getir():
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    return volume

def ses_ac():
    vol = ses_getir()
    vol.SetMasterVolumeLevelScalar(1.0, None)

def ses_kapa():
    vol = ses_getir()
    vol.SetMasterVolumeLevelScalar(0.0, None)

def ses_azalt():
    vol = ses_getir()
    current = vol.GetMasterVolumeLevelScalar()
    vol.SetMasterVolumeLevelScalar(max(0, current - 0.1), None)

def ses_arttir():
    vol = ses_getir()
    current = vol.GetMasterVolumeLevelScalar()
    vol.SetMasterVolumeLevelScalar(min(1, current + 0.1), None)

# ----------------------
# Fotoğraf çekme
# ----------------------
def fotograf_cek(dosya_adi="foto.jpg"):
    try:
        cam = cv2.VideoCapture(0)
        ret, frame = cam.read()
        if ret:
            frame = cv2.convertScaleAbs(frame, alpha=1.3, beta=40)
            cv2.imwrite(dosya_adi, frame)
            cam.release()
            return dosya_adi
        cam.release()
        return None
    except Exception as e:
        print("Fotoğraf çekilemedi:", e)
        return None

# ----------------------
# Ekran görüntüsü
# ----------------------
def ekran_goruntusu_al(dosya_adi="ekran.png"):
    try:
        img = ImageGrab.grab()
        img.save(dosya_adi)
        return dosya_adi
    except Exception as e:
        print("Ekran görüntüsü alınamadı:", e)
        return None

# ----------------------
# Mesaj Handler
# ----------------------
uyandirilan_kullanicilar = {}
            
OWNER_ID = 6515521531  # Bot sahibinin ID'si
USER_FILE = "user_ids.json"


# Nova sesli okuma fonksiyonu (geçici benzersiz dosya ile)
def sesli_soyle_nova(metin):
    # Benzersiz geçici dosya oluştur
    temp_file = os.path.join(tempfile.gettempdir(), f"nova_{uuid.uuid4().hex}.mp3")
    
    # TTS ile MP3 oluştur
    tts = gTTS(text=metin, lang='tr')
    tts.save(temp_file)
    
    # Pygame ile çal
    pygame.mixer.init()
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.stop()
    pygame.mixer.music.load(temp_file)
    pygame.mixer.music.play()

# Kullanıcı ID seti, dosyadan yükle
try:
    with open(USER_FILE, "r") as f:
        user_ids = set(json.load(f))
except Exception:
    user_ids = set()

bot = Bot(TOKEN)

# Kullanıcı IDsini kaydet ve dosyaya yaz
def save_user_id(user_id):
    user_ids.add(user_id)
    try:
        with open(USER_FILE, "w") as f:
            json.dump(list(user_ids), f)
    except Exception as e:
        print(f"[HATA - USER SAVE]: {e}")

import os
import json
import asyncio
import tempfile
import re
import webbrowser
import subprocess
from gtts import gTTS
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

async def mesaj_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_id = update.message.from_user.id
        kullanici_ekle(user_id)  # Kullanıcıyı kaydet
        user_mesaj = (update.message.text or "").strip()

        if not user_mesaj:
            await update.message.reply_text("Bir mesaj yazarsan yardımcı olurum.")
            return

        # Sahibine özel komutlar
        sahibe_ozel_komutlar = [
            "bilgisayarı kapat", "odam ne durumda", "ekran görüntüsü al",
            "ses aç", "ses kapat", "sessiz yap", "ses azalt", "ses artır",
            "botu kapat", "ekranı hep açık tut"
        ]

        if any(user_mesaj.lower().startswith(cmd) for cmd in sahibe_ozel_komutlar):
            if user_id != OWNER_ID:
                await update.message.reply_text("❌ Bu komutu sadece sahibi kullanabilir.")
                return

            # --- Botu kapat komutu ---
            if user_mesaj.lower() == "botu kapat":
                await update.message.reply_text("Bot 5 saniye içinde kapanıyor, herkese mesaj gönderiliyor...")

                try:
                    with open("users.json", "r", encoding="utf-8") as f:
                        users = json.load(f)
                except FileNotFoundError:
                    users = []

                for uid in users:
                    try:
                        await bot.send_message(chat_id=uid, text="Ben gidiyorum 👋 geliştiricim benimle ilgileniyor!")
                    except Exception as e:
                        print(f"[HATA - SHUTDOWN MESSAGE]: {e}")
                await asyncio.sleep(5)
                os._exit(0)
                return

            # --- Bilgisayarı kapat ---
            if user_mesaj.lower() == "bilgisayarı kapat":
                await update.message.reply_text("💻 Bilgisayar kapatılıyor...")
                os.system("shutdown /s /t 3")
                return

            # --- Odam ne durumda ---
            if user_mesaj.lower().startswith("odam ne durumda"):
                foto = fotograf_cek("oda.jpg")
                if foto:
                    with open(foto, "rb") as f:
                        await bot.send_photo(chat_id=OWNER_ID, photo=f, caption="📸 Odanın güncel durumu!")
                else:
                    await update.message.reply_text("📸 Fotoğraf çekilemedi.")
                return

            # --- Ekran görüntüsü al ---
            if user_mesaj.lower().startswith("ekran görüntüsü al"):
                ekran = ekran_goruntusu_al("ekran.png")
                if ekran:
                    with open(ekran, "rb") as f:
                        await bot.send_photo(chat_id=OWNER_ID, photo=f, caption="🖥️ Anlık ekran görüntüsü!")
                else:
                    await update.message.reply_text("🖥️ Ekran görüntüsü alınamadı.")
                return

            # --- Ekranı hep açık tut ---
            if user_mesaj.lower() == "ekranı hep açık tut":
                await update.message.reply_text("🔆 Ekran açık kalacak mod aktif! YouTube videosu açılıyor...")

                # YouTube videosunu aç
                webbrowser.open("https://www.youtube.com/watch?v=Qe0lu_4BIe0")

                # Windows uyku modunu kapat (ekran kapanmasın)
                try:
                    subprocess.run(
                        'powercfg /change monitor-timeout-ac 0', shell=True
                    )
                    subprocess.run(
                        'powercfg /change standby-timeout-ac 0', shell=True
                    )
                    await update.message.reply_text("💡 Bilgisayarın ekranı artık kapanmayacak.")
                except Exception as e:
                    await update.message.reply_text(f"⚠️ Uyku modu devre dışı bırakılamadı: {e}")
                return

            # --- Ses kontrolü ---
            if "ses aç" in user_mesaj.lower():
                ses_ac()
                await update.message.reply_text("🔊 Ses açıldı!")
                return
            if "ses kapat" in user_mesaj.lower() or "sessiz yap" in user_mesaj.lower():
                ses_kapa()
                await update.message.reply_text("🔇 Ses kapatıldı!")
                return
            if "ses azalt" in user_mesaj.lower():
                ses_azalt()
                await update.message.reply_text("🔉 Ses biraz kısıldı!")
                return
            if "ses artır" in user_mesaj.lower():
                ses_arttir()
                await update.message.reply_text("🔊 Ses biraz artırıldı!")
                return

        # --- Nova/Gemma cevabı ---
        hafiza = hafiza_yukle(user_id)
        dusunen_mesaj = await update.message.reply_text("💬 Nova düşünüyor...")

        try:
            cevap = await nova_cevap(user_mesaj, hafiza, user_id)
        except Exception as e:
            cevap = f"⚠️ Nova cevabı alınamadı: {e}"

        hafiza_kaydet(user_id, hafiza)

        # Kod bloklarını ayır
        kod_bloklari = re.findall(r"```(.*?)```", cevap, re.DOTALL)
        metin = re.sub(r"```.*?```", "", cevap, flags=re.DOTALL)

        if metin.strip():
            try:
                if len(metin.strip()) <= 4000:
                    await dusunen_mesaj.edit_text(metin.strip())
                else:
                    await dusunen_mesaj.delete()
                    parcalar = [metin[i:i+1000] for i in range(0, len(metin), 1000)]
                    for parca in parcalar:
                        await update.message.reply_text(parca, parse_mode=None, disable_web_page_preview=True)
                        await asyncio.sleep(0.05)
            except Exception:
                await update.message.reply_text(metin.strip())

        for kod in kod_bloklari:
            butonlar = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton("Kopyala", switch_inline_query_current_chat=kod.strip())]
            ])
            await update.message.reply_text(
                f"```\n{kod.strip()}\n```",
                parse_mode='MarkdownV2',
                reply_markup=butonlar
            )

        # Ses kaydı
        try:
            temiz_cevap = re.sub(r'[^\w\s,.!?-]', '', cevap)
            tts = gTTS(temiz_cevap, lang='tr')
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
                tts.save(f.name)
                await update.message.reply_audio(audio=open(f.name, "rb"))
        except Exception as e:
            print(f"[HATA - TTS]: {e}")

    except Exception as e:
        await update.message.reply_text(f"⚠️ Bir hata oluştu: {e}")
        print(f"[HATA - mesaj_handler]: {e}")

# Konum mesajlarını işleyen ayrı handler
async def konum_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.location and update.message.from_user.id == OWNER_ID:
        lat = update.message.location.latitude
        lon = update.message.location.longitude

        url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lon}&zoom=18&addressdetails=1"
        resp = requests.get(url, headers={"User-Agent": "NovaBot"}).json()
        adres = resp.get("display_name", "Adres bulunamadı.")

        await update.message.reply_text(f"📍 Şu anda buradasın:\n\n{adres}")

# ----------------------
# Mesaj handler
# ----------------------

# ... (Mevcut diğer kodlarınız)

# Arka planda çalışacak hatırlatıcı kontrolü
async def hatirlatma_loop(bot):
    while True:
        now = datetime.now()
        gecen_hatirlatmalar = []
        for h in hatirlatmalar_global[:]:
            try:
                hatirlatma_tarih_saat = datetime.strptime(h["tarih_saat"], "%d.%m.%Y %H:%M")
                if now >= hatirlatma_tarih_saat:
                    user_id = h['user_id']
                    
                    # Kullanıcıyı uyandırma listesine ekle
                    uyandirilan_kullanicilar[user_id] = True

                    # Kullanıcı yanıt verene kadar döngüde bildirim gönder
                    while user_id in uyandirilan_kullanicilar:
                        # Eğer hatırlatma ana listeden silinmişse döngüyü durdur
                        if h not in hatirlatmalar_global:
                            break
                        
                        await bot.send_message(chat_id=user_id, text=f"⏰ Hatırlatma: {h['mesaj']}")
                        
                        temp_file = os.path.join(tempfile.gettempdir(), f"nova_alarm_{uuid.uuid4().hex}.mp3")
                        try:
                            tts = gTTS(text="Alarm!", lang="tr")
                            tts.save(temp_file)
                            with open(temp_file, "rb") as audio_file:
                                await bot.send_voice(chat_id=user_id, voice=audio_file)
                        except Exception as e:
                            print(f"Sesli mesaj gönderilirken hata oluştu: {e}")
                        finally:
                            if os.path.exists(temp_file):
                                os.remove(temp_file)
                        
                        await asyncio.sleep(1) # Her bir mesajdan sonra 1 saniye bekle
                    
                    gecen_hatirlatmalar.append(h)
            except ValueError:
                gecen_hatirlatmalar.append(h)
        
        for h in gecen_hatirlatmalar:
            if h in hatirlatmalar_global:
                hatirlatmalar_global.remove(h)
        
        await asyncio.sleep(60)
# ----------------------
# Fotoğraf çekme
# ----------------------
def fotograf_cek(dosya_adi="foto.jpg"):
    try:
        cam = cv2.VideoCapture(0)
        ret, frame = cam.read()
        if ret:
            # Parlaklık ve kontrast ayarı
            frame = cv2.convertScaleAbs(frame, alpha=1.3, beta=40)
            
            # Fotoğrafı kaydet
            cv2.imwrite(dosya_adi, frame)
            
            cam.release()
            return dosya_adi
        
        cam.release()
        return None
    except Exception as e:
        print("Fotoğraf çekilemedi:", e)
        return None


# ----------------------
# Botu başlat
# ----------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋✨ Nova: Merhaba! Ben Nova 🧠💫\n"
        "Beni tanımak için aşağıdaki komutu kullanabilirsin:\n\n"
        "📚 'kimsin' yaz → Sana neler yapabileceğimi göstereceğim! 😎🚀"
    )

async def start_bot():
    # Fotoğraf çek ve gönder
    foto = "foto.jpg"
    bot = Bot(TOKEN)
    await bot.send_photo(
        chat_id=OWNER_ID,
        photo=open(foto, "rb"),
        caption="📸 Bilgisayar Açıldı! ✅"
    )

    # 🔹 Açılışta herkese mesaj gönder
    try:
        with open("users.json", "r", encoding="utf-8") as f:
            users = json.load(f)
    except FileNotFoundError:
        users = []

    if users:
        for user_id in users:
            try:
                await bot.send_message(chat_id=user_id, text="🤖 Nova web sitesi çıktı !! 🥳🎉 \n https://metogram7.github.io/nova-web")
                await asyncio.sleep(0.5)
            except Exception as e:
                print(f"{user_id} mesaj gönderilemedi: {e}")
    else:
        print("Hiç kullanıcı bulunamadı, açılış mesajı atlanıyor.")

    # Telegram botu başlat
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), mesaj_handler))

    print("Nova Telegram botu çalışıyor...")
    await app.run_polling()

# ----------------------
# Başlat fonksiyonu
# ----------------------
def baslat():
    asyncio.run(start_bot())

# ----------------------
if __name__ == "__main__":
    baslat()
