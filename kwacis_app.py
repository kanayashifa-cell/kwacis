import streamlit as st
import os
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

st.set_page_config(page_title="Kwacis Cookies Platform", page_icon="🍪", layout="wide", initial_sidebar_state="expanded")

DG="#1A3C34"; MG="#24524A"; LG="#2E6B61"; ACC="#4CAF7D"; WH="#FFFFFF"; SW="#F5F5F0"
GLD="#D4AF37"; RD="#E74C3C"; PU="#9C59B6"; BL="#3498DB"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700;800&display=swap');

/* Base Font & Theme */
html, body, .stApp {{ font-family: 'Montserrat', sans-serif; background-color: {DG}; color: {WH}; }}

/* Typography - carefully excluding material icons */
h1, h2, h3, h4, h5 {{ font-family: 'Montserrat', sans-serif !important; color: {WH} !important; font-weight: 700 !important; }}
p, li, label {{ color: {SW}; font-family: 'Montserrat', sans-serif; }}

/* Material Icons Explicit Fix */
span[class*="material"], i[class*="material"], .material-symbols-rounded, [data-testid="stIconMaterial"] {{ font-family: 'Material Symbols Rounded', 'Material Icons', sans-serif !important; }}

/* Sidebar Improvements */
[data-testid="stSidebar"] {{ background-color: {MG} !important; border-right: 1px solid {LG}; }}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3, [data-testid="stSidebar"] p, [data-testid="stSidebar"] label, [data-testid="stSidebar"] div {{ color: {WH} !important; }}

/* Metric Cards */
[data-testid="metric-container"] {{ background: linear-gradient(145deg, {MG}, {DG}); border: 1px solid {LG}; border-radius: 12px; padding: 16px; box-shadow: 0 4px 10px rgba(0,0,0,0.15); }}
[data-testid="metric-container"] label {{ color: {ACC} !important; font-weight: 600 !important; font-size: 0.9rem !important; }}
[data-testid="metric-container"] [data-testid="stMetricValue"] {{ color: {WH} !important; font-size: 2rem !important; font-weight: 800 !important; }}

/* Buttons */
.stButton>button {{ background: linear-gradient(135deg, {ACC}, {LG}); color: {WH} !important; font-family: 'Montserrat', sans-serif !important; font-weight: 600; border: none; border-radius: 8px; padding: 0.6rem 1.5rem; transition: all 0.3s ease; box-shadow: 0 2px 8px rgba(76,175,125,0.3); }}
.stButton>button:hover {{ transform: translateY(-3px); box-shadow: 0 6px 20px rgba(76,175,125,0.5); border: none; color: {WH} !important; }}
.stButton>button:active {{ transform: translateY(0); }}

/* Cards & Containers */
.card {{ background: {MG}; border: 1px solid rgba(255,255,255,0.05); border-radius: 16px; padding: 1.5rem; margin-bottom: 1.2rem; box-shadow: 0 8px 24px rgba(0,0,0,0.12); transition: transform 0.2s; }}
.card:hover {{ transform: translateY(-2px); border-color: {LG}; }}
.card-title {{ font-size: 1.1rem; font-weight: 700; color: {ACC}; margin-bottom: 0.5rem; }}
.bg {{ background: {DG}; border: 1px solid {LG}; border-radius: 12px; padding: 1.2rem; margin-bottom: 0.8rem; }}

/* Badges */
.b-g {{ background: rgba(76,175,125,0.2); color: {ACC}; border: 1px solid {ACC}; font-size: 0.75rem; font-weight: 600; padding: 0.2rem 0.8rem; border-radius: 20px; display: inline-block; margin: 0.1rem; }}
.b-gd {{ background: rgba(212,175,55,0.2); color: {GLD}; border: 1px solid {GLD}; font-size: 0.75rem; font-weight: 700; padding: 0.2rem 0.8rem; border-radius: 20px; display: inline-block; margin: 0.1rem; }}
.b-r {{ background: rgba(231,76,60,0.2); color: {RD}; border: 1px solid {RD}; font-size: 0.75rem; font-weight: 700; padding: 0.2rem 0.8rem; border-radius: 20px; display: inline-block; margin: 0.1rem; }}
.b-gr {{ background: rgba(255,255,255,0.1); color: {WH}; border: 1px solid rgba(255,255,255,0.2); font-size: 0.75rem; font-weight: 600; padding: 0.2rem 0.8rem; border-radius: 20px; display: inline-block; margin: 0.1rem; }}
.b-pu {{ background: rgba(156,89,182,0.2); color: #C39BD3; border: 1px solid {PU}; font-size: 0.75rem; font-weight: 600; padding: 0.2rem 0.8rem; border-radius: 20px; display: inline-block; margin: 0.1rem; }}
.b-bl {{ background: rgba(52,152,219,0.2); color: #85C1E9; border: 1px solid {BL}; font-size: 0.75rem; font-weight: 600; padding: 0.2rem 0.8rem; border-radius: 20px; display: inline-block; margin: 0.1rem; }}

/* Alerts & Banners */
.alert {{ background: rgba(231,76,60,0.1); border-left: 4px solid {RD}; border-radius: 8px; padding: 1rem 1.5rem; margin: 1rem 0; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }}
.info {{ background: rgba(76,175,125,0.1); border-left: 4px solid {ACC}; border-radius: 8px; padding: 1rem 1.5rem; margin: 1rem 0; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }}
.promo-banner {{ background: linear-gradient(135deg, rgba(212,175,55,0.15), rgba(212,175,55,0.05)); border: 1px solid {GLD}; border-left: 4px solid {GLD}; border-radius: 8px; padding: 1rem 1.5rem; margin: 1rem 0; }}

/* Form Inputs */
.stTextInput>div>div>input, .stNumberInput>div>div>input, .stTextArea>div>div>textarea {{ background: {MG} !important; border: 1px solid {LG} !important; color: {WH} !important; font-family: 'Montserrat', sans-serif !important; border-radius: 8px !important; padding: 0.5rem 1rem !important; transition: border-color 0.3s; }}
.stSelectbox>div>div {{ background: {MG} !important; border: 1px solid {LG} !important; color: {WH} !important; font-family: 'Montserrat', sans-serif !important; border-radius: 8px !important; transition: border-color 0.3s; }}
.stSelectbox>div>div:focus, .stTextInput>div>div>input:focus, .stNumberInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {{ border-color: {ACC} !important; box-shadow: 0 0 0 1px {ACC} !important; }}
.stTextInput label, .stSelectbox label, .stNumberInput label, .stTextArea label, .stRadio label {{ color: {SW} !important; font-weight: 600 !important; margin-bottom: 0.3rem !important; }}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{ background: {MG}; border-radius: 12px; padding: 4px; box-shadow: inset 0 2px 4px rgba(0,0,0,0.1); gap: 4px; }}
.stTabs [data-baseweb="tab"] {{ color: {SW} !important; font-family: 'Montserrat', sans-serif !important; font-weight: 600; border-radius: 8px; padding: 0.5rem 1rem; transition: all 0.2s; }}
.stTabs [aria-selected="true"] {{ background: {ACC} !important; color: {WH} !important; box-shadow: 0 2px 8px rgba(0,0,0,0.15); }}
.stTabs [data-baseweb="tab"]:hover:not([aria-selected="true"]) {{ background: rgba(255,255,255,0.05); }}

/* Divider */
hr {{ border-color: {LG}; opacity: 0.5; margin: 2rem 0; }}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════
# SEED DATA
# ══════════════════════════════════════════════
PRODUCTS_DEFAULT = {
    "Kwacis Seed Cheesecake":       {"price":60000,"stock":15,"type":"cake",    "desc":"Cheesecake sehat berbasis mocaf, bebas gluten, topping biji-bijian lengkap.","benefits":["Bebas Gluten","Tinggi Serat","Lemak Sehat","Antioksidan"],"emoji":"🍰","image":"cake.jpg","active":True,"diskon":0},
    "Kwacis Seed Cookies Original": {"price":29000,"stock":42,"type":"cookies", "desc":"Cookies mocaf bebas gluten dengan campuran biji-bijian premium.","benefits":["Bebas Gluten","Tinggi Serat","Pemanis Alami","Cocok Diet"],"emoji":"🍪","image":"original.jpg","active":True,"diskon":0},
    "Kwacis Seed Cookies Cokelat":  {"price":29000,"stock":38,"type":"cookies", "desc":"Varian cokelat cookies mocaf bebas gluten, kaya antioksidan.","benefits":["Bebas Gluten","Antioksidan","Pemanis Alami","Tinggi Serat"],"emoji":"🍫","image":"cokelat.jpg","active":True,"diskon":0},
    "Kwacis Seed Brownies Small":   {"price":35000,"stock":20,"type":"brownies","desc":"Brownies sehat 10×10 cm, tanpa tepung terigu, topping biji-bijian.","benefits":["Bebas Gluten","Rendah Gula","Tinggi Serat","Cocok Menyusui"],"emoji":"🟫","image":"brownies.jpg","active":True,"diskon":0},
    "Kwacis Seed Brownies Medium":  {"price":70000,"stock":12,"type":"brownies","desc":"Brownies sehat 10×20 cm, porsi keluarga kecil.","benefits":["Bebas Gluten","Rendah Gula","Tinggi Serat","Cocok Menyusui"],"emoji":"🟫","image":"brownies.jpg","active":True,"diskon":0},
    "Kwacis Seed Brownies Large":   {"price":125000,"stock":8,"type":"brownies","desc":"Brownies sehat 20×20 cm, porsi berbagi bersama keluarga.","benefits":["Bebas Gluten","Rendah Gula","Tinggi Serat","Cocok Menyusui"],"emoji":"🟫","image":"brownies.jpg","active":True,"diskon":0},
}
INGREDIENTS_DEFAULT = {
    "Tepung Mocaf":  {"stock_kg":12.0,"stok_aman_kg":5.0,"price_per_kg":15000},
    "Almond":        {"stock_kg":3.0, "stok_aman_kg":4.0,"price_per_kg":120000},
    "Chia Seed":     {"stock_kg":2.0, "stok_aman_kg":2.0,"price_per_kg":80000},
    "Flaxseed":      {"stock_kg":1.5, "stok_aman_kg":1.5,"price_per_kg":60000},
    "Wijen":         {"stock_kg":4.0, "stok_aman_kg":2.0,"price_per_kg":35000},
    "Biji Labu":     {"stock_kg":1.2, "stok_aman_kg":1.5,"price_per_kg":70000},
    "Gula Palem":    {"stock_kg":8.0, "stok_aman_kg":3.0,"price_per_kg":25000},
    "Dark Chocolate":{"stock_kg":5.0, "stok_aman_kg":2.0,"price_per_kg":90000},
}
RECIPE_PER_BATCH = {"Tepung Mocaf":0.50,"Almond":0.10,"Chia Seed":0.05,"Flaxseed":0.04,"Wijen":0.08,"Biji Labu":0.06,"Gula Palem":0.15,"Dark Chocolate":0.12}

# Customer eksternal permanen (dari marketplace, offline, WA)
# Tipe: "ibu_anak" | "health_conscious" | "price_sensitive" | "explorer" | "loyal"
EXT_CUSTOMERS = [
    # ── IBU & ANAK ──
    {"Nama":"Rini Hartati",    "Kota":"Surabaya","Tujuan":"Cari camilan aman untuk menyusui","Snack Fav":"Cake & brownies","Usia":32,"Sumber":"Shopee",        "Tipe":"ibu_anak"},
    {"Nama":"Nurul Aini",      "Kota":"Surabaya","Tujuan":"Hamil 7 bulan, butuh camilan bergizi","Snack Fav":"Cake & brownies","Usia":29,"Sumber":"Instagram", "Tipe":"ibu_anak"},
    {"Nama":"Mega Putri",      "Kota":"Bandung", "Tujuan":"Snack sehat untuk anak batita saya","Snack Fav":"Cake & brownies","Usia":31,"Sumber":"WhatsApp",    "Tipe":"ibu_anak"},
    {"Nama":"Putri Wulandari", "Kota":"Semarang","Tujuan":"Menyusui, mau jaga asupan tetap sehat","Snack Fav":"Cake & brownies","Usia":30,"Sumber":"WhatsApp","Tipe":"ibu_anak"},
    # ── HEALTH CONSCIOUS ──
    {"Nama":"Sari Indah",      "Kota":"Bandung", "Tujuan":"Intoleransi gluten, harus ketat","Snack Fav":"Cokelat & manis","Usia":35,"Sumber":"Shopee",         "Tipe":"health_conscious"},
    {"Nama":"Lina Kurnia",     "Kota":"Semarang","Tujuan":"Diet clean eating sudah 6 bulan","Snack Fav":"Cokelat & manis","Usia":38,"Sumber":"Offline Store",  "Tipe":"health_conscious"},
    {"Nama":"Hana Safitri",    "Kota":"Jakarta", "Tujuan":"Celiac disease, strictly gluten-free","Snack Fav":"Original / gurih","Usia":26,"Sumber":"Instagram","Tipe":"health_conscious"},
    {"Nama":"Yani Pertiwi",    "Kota":"Jakarta", "Tujuan":"Jaga kolesterol, pilih bahan alami","Snack Fav":"Cokelat & manis","Usia":41,"Sumber":"Instagram",   "Tipe":"health_conscious"},
    # ── PRICE SENSITIVE ──
    {"Nama":"Andi Wijaya",     "Kota":"Jakarta", "Tujuan":"Cari yang murah tapi tetap sehat","Snack Fav":"Original / gurih","Usia":22,"Sumber":"Shopee",       "Tipe":"price_sensitive"},
    {"Nama":"Cindy Rahayu",    "Kota":"Bandung", "Tujuan":"Beli kalau ada promo atau diskon","Snack Fav":"Cokelat & manis","Usia":24,"Sumber":"Shopee",         "Tipe":"price_sensitive"},
    {"Nama":"Dewi Lestari",    "Kota":"Jakarta", "Tujuan":"Budget terbatas, pilih yang value for money","Snack Fav":"Original / gurih","Usia":27,"Sumber":"WhatsApp","Tipe":"price_sensitive"},
    # ── COBA-COBA / EXPLORER ──
    {"Nama":"Budi Santoso",    "Kota":"Malang",  "Tujuan":"Penasaran, mau coba-coba dulu","Snack Fav":"Semua suka",     "Usia":45,"Sumber":"Offline Store",    "Tipe":"explorer"},
    {"Nama":"Rizky Pratama",   "Kota":"Surabaya","Tujuan":"Baru tahu Kwacis dari teman","Snack Fav":"Cokelat & manis","Usia":20,"Sumber":"Shopee",              "Tipe":"explorer"},
    {"Nama":"Tono Wibowo",     "Kota":"Malang",  "Tujuan":"Lihat di toko, iseng coba","Snack Fav":"Semua suka",        "Usia":50,"Sumber":"Offline Store",     "Tipe":"explorer"},
    # ── PEMBELI RUTIN / LOYAL ──
    {"Nama":"Doni Saputra",    "Kota":"Surabaya","Tujuan":"Sudah langganan, beli tiap bulan","Snack Fav":"Original / gurih","Usia":33,"Sumber":"Offline Store", "Tipe":"loyal"},
]

TESTIMONIALS=[
    {"nama":"Rina S.","kota":"Surabaya","rating":5,"teks":"Cookies-nya enak banget, nggak nyangka bebas gluten tapi renyah!"},
    {"nama":"Budi W.","kota":"Jakarta","rating":5,"teks":"Brownies-nya jadi favorit keluarga, beli rutin tiap bulan."},
    {"nama":"Sinta A.","kota":"Bandung","rating":4,"teks":"Cocok banget buat ibu menyusui seperti saya, sehat dan tetap lezat."},
    {"nama":"Dian P.","kota":"Malang","rating":5,"teks":"Udah cobain varian cokelat, bikin ketagihan! Recommended."},
]
OFFLINE_STORES=[
    {"nama":"Health Store Surabaya","alamat":"Jl. Darmo No. 45, Surabaya"},
    {"nama":"Organic Market Jakarta","alamat":"Jl. Kemang Raya No. 12, Jakarta"},
    {"nama":"Natural Goods Bandung","alamat":"Jl. Dago No. 88, Bandung"},
    {"nama":"Healthy Corner Malang","alamat":"Jl. Soekarno-Hatta No. 30, Malang"},
]
FAQ_DATA=[
    {"q":"Apa itu gluten-free?","a":"Gluten-free berarti produk tidak mengandung gluten, protein yang ditemukan dalam gandum. Kwacis menggunakan tepung mocaf (singkong) sebagai pengganti tepung terigu, sehingga lebih ramah untuk pencernaan."},
    {"q":"Apa manfaat serat dalam Kwacis?","a":"Serat membantu menjaga rasa kenyang lebih lama, mendukung kesehatan pencernaan, dan membantu mengontrol kadar gula darah. Kwacis kaya serat dari kombinasi biji-bijian premium."},
    {"q":"Apakah aman untuk ibu menyusui?","a":"Ya! Kwacis sangat cocok untuk ibu menyusui karena mengandung biji-bijian bergizi tinggi seperti flaxseed, chia seed, dan almond yang mendukung produksi ASI."},
    {"q":"Mengapa harga Kwacis lebih mahal dari cookies biasa?","a":"Kwacis menggunakan bahan premium seperti almond, chia seed, flaxseed, dan tepung mocaf yang kualitasnya lebih tinggi. Nilai gizinya jauh lebih lengkap dibandingkan cookies biasa."},
    {"q":"Berapa lama daya tahan produk?","a":"Kwacis Cookies dan Brownies bertahan 7-14 hari suhu ruang, lebih lama di lemari es. Cheesecake simpan di kulkas dan konsumsi dalam 5 hari."},
    {"q":"Apakah ada kandungan gula rafinasi?","a":"Tidak. Kwacis menggunakan pemanis alami seperti gula palem, sehingga lebih sehat dan tidak menyebabkan lonjakan gula darah yang drastis."},
]

# ══════════════════════════════════════════════
# SESSION STATE
# ══════════════════════════════════════════════
def init_state():
    defs={
        "logged_in":False,"role":None,"current_user":None,
        "users_db":{},
        "admin_users":{"admin":"kwacis2025","owner":"kwacis_owner"},
        "products":{k:dict(v) for k,v in PRODUCTS_DEFAULT.items()},
        "ingredients":{k:dict(v) for k,v in INGREDIENTS_DEFAULT.items()},
        "sales_live":[],"orders":[],"cart":{},"purchase_orders":[],
        "promos":{},
        "edit_product":None,"edit_ing":None,
    }
    for k,v in defs.items():
        if k not in st.session_state: st.session_state[k]=v
init_state()

# ══════════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════════
def fmt(v): return f"Rp {v:,.0f}".replace(",",".")
def stars(n): return "⭐"*n

def harga_efektif(pname):
    p=st.session_state.products.get(pname,{})
    disc=st.session_state.promos.get(pname,{}).get("diskon",0)
    return int(p.get("price",0)*(1-disc/100))

@st.cache_data
def gen_sales_seed():
    np.random.seed(42)
    pnames=list(PRODUCTS_DEFAULT.keys())
    df=pd.DataFrame({
        "Tanggal":pd.date_range("2025-01-01",periods=180,freq="D"),
        "Produk":np.random.choice(pnames,180),
        "Qty":np.random.randint(1,15,180),
        "Channel":np.random.choice(["Shopee","Offline Store","WhatsApp","Instagram"],180),
        "Kota":np.random.choice(["Surabaya","Jakarta","Bandung","Malang","Semarang"],180),
    })
    pm={k:v["price"] for k,v in PRODUCTS_DEFAULT.items()}
    df["Revenue"]=df.apply(lambda r:r["Qty"]*pm.get(r["Produk"],29000),axis=1)
    return df

def get_all_sales():
    """Gabung data seed + live orders dari website"""
    base=gen_sales_seed().copy()
    if st.session_state.sales_live:
        live=pd.DataFrame(st.session_state.sales_live)
        return pd.concat([base,live],ignore_index=True)
    return base

# ── SEGMENTASI ──
def classify_segment(goal="", habit="", dietary="", age=25, tipe=""):
    """
    Tipe (prioritas utama untuk data eksternal):
      ibu_anak       → Ibu & Anak
      health_conscious → Health Conscious
      price_sensitive  → Price Sensitive
      explorer         → Coba-Coba
      loyal            → Pembeli Rutin
    Fallback (untuk akun website yang isi form):
      tujuan/pantangan dianalisis secara teks.
    """
    goal = goal or ""; habit = habit or ""; dietary = dietary or ""; tipe = tipe or ""
    g = goal.lower(); h = habit.lower(); d = dietary.lower()
    # Prioritas: pakai field Tipe kalau tersedia
    if tipe == "ibu_anak":         return "Ibu & Anak"
    if tipe == "health_conscious":  return "Health Conscious"
    if tipe == "price_sensitive":   return "Price Sensitive"
    if tipe == "explorer":          return "Coba-Coba"
    if tipe == "loyal":             return "Pembeli Rutin"
    # Fallback dari teks (untuk akun website)
    if any(k in g for k in ["menyusui","hamil","anak","bayi","mpasi"]): return "Ibu & Anak"
    if any(k in g for k in ["murah","promo","diskon","hemat","budget"]): return "Price Sensitive"
    if any(k in g for k in ["coba","penasaran","iseng","baru tahu"]):   return "Coba-Coba"
    if any(k in g for k in ["diet","gluten","kolesterol","kalori","sehat","clean"]) or \
       any(k in d for k in ["gluten","rendah gula","vegan"]):            return "Health Conscious"
    return "Pembeli Rutin"

SEG_META={
    "Ibu & Anak":      {"icon":"👩‍👧","warna":PU,  "desc":"Ibu menyusui, hamil, atau cari camilan aman untuk anak. Prioritas keamanan bahan & kandungan gizi.","saran":"Tonjolkan manfaat ASI & bebas bahan berbahaya. Promo bundling paket keluarga."},
    "Health Conscious":{"icon":"🥗","warna":ACC, "desc":"Sadar gizi, pilih produk berdasarkan label & kandungan. Sering cek komposisi sebelum beli.","saran":"Konten edukasi nutrisi, info kalori per sajian, bundling cookies + info biji-bijian."},
    "Price Sensitive": {"icon":"💸","warna":GLD, "desc":"Keputusan beli dipengaruhi harga & promo. Loyal kalau harga kompetitif atau ada flash sale.","saran":"Flash sale, bundling hemat, free ongkir minimum pembelian, notifikasi promo."},
    "Coba-Coba":       {"icon":"🔍","warna":BL,  "desc":"Baru mengenal Kwacis, belum punya loyalitas. Potensial jadi pelanggan tetap kalau pengalaman pertama bagus.","saran":"Sampler pack / mini size, diskon first order, follow-up WA setelah beli."},
    "Pembeli Rutin":   {"icon":"🔁","warna":LG,  "desc":"Sudah kenal produk, beli rutin tanpa perlu banyak dorongan. Aset loyalitas utama.","saran":"Program loyalitas, diskon repeat order, early access produk baru."},
    "Tidak diketahui": {"icon":"❓","warna":"#888","desc":"Belum mengisi profil atau data belum cukup untuk dianalisis.","saran":"Dorong lengkapi profil untuk rekomendasi personal."},
}

def build_all_customers():
    rows=[]
    # 1. Akun website
    for un,ud in st.session_state.users_db.items():
        seg=classify_segment(ud.get("goal",""),ud.get("habit",""),ud.get("dietary",""),ud.get("age",25)) if ud.get("profile_done") else "Tidak diketahui"
        rows.append({"Nama":ud.get("name",un),"Kota":ud.get("kota","-"),"Usia":ud.get("age","-"),
                     "Tujuan":ud.get("goal","-") or "-","Snack Fav":ud.get("habit","-") or "-",
                     "Sumber":"Website","Segmen":seg})
    # 2. Eksternal
    for e in EXT_CUSTOMERS:
        seg=classify_segment(e["Tujuan"],e["Snack Fav"],"",e["Usia"],e.get("Tipe",""))
        rows.append({"Nama":e["Nama"],"Kota":e["Kota"],"Usia":e["Usia"],"Tujuan":e["Tujuan"],
                     "Snack Fav":e["Snack Fav"],"Sumber":e["Sumber"],"Segmen":seg})
    return pd.DataFrame(rows)

# ── FORECAST ──
def compute_forecast():
    SALES=get_all_sales()
    rows=[]
    for pname in st.session_state.products:
        ps=SALES[SALES["Produk"]==pname].copy()
        ps["Tanggal"]=pd.to_datetime(ps["Tanggal"])
        weekly=ps.set_index("Tanggal").resample("W")["Qty"].sum().reset_index()
        if len(weekly)<2:
            avg_w,trend_pct=10,0.0
        else:
            recent=weekly["Qty"].values[-4:]
            older=weekly["Qty"].values[-8:-4] if len(weekly)>=8 else weekly["Qty"].values[:max(1,len(weekly)-4)]
            avg_r=float(recent.mean()) if len(recent) else 10.0
            avg_o=float(older.mean()) if len(older) else avg_r
            trend_pct=round(((avg_r-avg_o)/max(avg_o,0.1))*100,1)
            avg_w=avg_r
        fc4=int(avg_w*4*(1+max(trend_pct/100,-0.3)))
        buf=int(fc4*1.10)
        rows.append({"Produk":pname,"Rata-rata Terjual/Minggu":round(avg_w,1),
                     "Tren Penjualan (%)":trend_pct,
                     "Perkiraan Terjual 4 Minggu":fc4,
                     "Target Produksi (+ cadangan 10%)":buf})
    return pd.DataFrame(rows)

# ── INVENTORY ──
def compute_inventory(fc_df):
    rows=[]
    total_prod=fc_df["Target Produksi (+ cadangan 10%)"].sum()
    total_batches=total_prod/100
    for ing,data in st.session_state.ingredients.items():
        kg_pb=RECIPE_PER_BATCH.get(ing,0)
        needed=round(kg_pb*total_batches,2)
        stock=data["stock_kg"]
        safe=data["stok_aman_kg"]        # stok cadangan = tidak boleh dipakai produksi
        bisa_pakai=max(stock-safe,0)     # stok yang boleh digunakan
        kurang=round(max(needed-bisa_pakai,0),2)
        # Saran beli: supaya setelah produksi selesai, sisa stok = cadangan aman
        # Rumus: beli = (kebutuhan produksi + cadangan aman) - stok sekarang
        saran=round(max((needed+safe)-stock,0),2)
        if stock>=needed+safe:
            status="✅ Aman"
        elif stock>=needed:
            status="⚡ Mepet"
        else:
            status="⚠️ Kurang"
        rows.append({
            "Bahan Baku":ing,
            "Stok Sekarang (kg)":stock,
            "Dibutuhkan Produksi (kg)":needed,
            "Stok Cadangan Aman (kg)":safe,
            "Bisa Dipakai Produksi (kg)":round(bisa_pakai,2),
            "Kekurangan (kg)":kurang,
            "Saran Beli (kg)":saran,
            "Harga/kg":data.get("price_per_kg",0),
            "Status":status,
        })
    return pd.DataFrame(rows)

def recommend_shipping(city,wt,ptype):
    if ptype in ["cake","brownies"]:
        if city in ["Jakarta","Surabaya","Bandung"]: return {"kurir":"JNE YES","alasan":"Pengiriman cepat, aman untuk produk fragile.","estimasi":"1-2 hari"}
        return {"kurir":"SiCepat BEST","alasan":"Same-day tersedia, cocok produk rapuh.","estimasi":"2-3 hari"}
    if wt<=1: return {"kurir":"J&T Express","alasan":"Hemat biaya, cocok produk kering ringan.","estimasi":"2-3 hari"}
    return {"kurir":"JNE REG","alasan":"Harga terjangkau untuk berat >1 kg.","estimasi":"2-4 hari"}

def recommend_product(age,goal,habit,dietary):
    recs=[]
    if "diet" in goal.lower() or "gluten" in dietary.lower(): recs.append("Kwacis Seed Cookies Original")
    if "menyusui" in goal.lower(): recs.append("Kwacis Seed Brownies Medium")
    if "cokelat" in habit.lower() or "manis" in habit.lower(): recs.append("Kwacis Seed Cookies Cokelat")
    if age>40: recs.append("Kwacis Seed Cookies Original")
    if not recs: recs=["Kwacis Seed Cookies Original","Kwacis Seed Cookies Cokelat"]
    seen,out=set(),[]
    for r in recs:
        if r not in seen and r in st.session_state.products: seen.add(r); out.append(r)
    return out[:2]

# ══════════════════════════════════════════════
# AUTH
# ══════════════════════════════════════════════
def auth_page():
    c1,c2,c3=st.columns([1, 1.2, 1])
    with c2:
        st.markdown("<br><br>",unsafe_allow_html=True)
        logo_path = "Logo-Kwicee-Cookies.png" if os.path.exists("Logo-Kwicee-Cookies.png") else ("logo.png" if os.path.exists("logo.png") else None)
        if logo_path:
            cl1, cl2, cl3 = st.columns([1, 2, 1])
            with cl2:
                st.image(logo_path, use_container_width=True)
            st.markdown(f'<div style="text-align:center;margin-bottom:1.5rem;"><p style="color:{ACC};font-weight:600;letter-spacing:3px;font-size:.9rem;">HEALTHY SNACK PLATFORM</p></div>',unsafe_allow_html=True)
        else:
            st.markdown(f'<div style="text-align:center;margin-bottom:1.5rem;"><div style="font-size:4rem;">🍪</div><h1 style="font-size:2.5rem;color:{WH};margin:0;">KWACIS</h1><p style="color:{ACC};font-weight:600;letter-spacing:3px;font-size:.9rem;">HEALTHY SNACK PLATFORM</p></div>',unsafe_allow_html=True)
        tl,tr,ta=st.tabs(["🔑 Login","📝 Daftar","🔧 Admin"])
        with tl:
            with st.form("lf"):
                un=st.text_input("Username"); pw=st.text_input("Password",type="password")
                if st.form_submit_button("Masuk",use_container_width=True):
                    db=st.session_state.users_db
                    if un in db and db[un]["password"]==pw:
                        st.session_state.update({"logged_in":True,"role":"customer","current_user":un,"cart":{}})
                        st.rerun()
                    else: st.error("Username atau password salah.")
        with tr:
            with st.form("rf"):
                rn=st.text_input("Nama Lengkap"); ru=st.text_input("Username (unik)")
                re=st.text_input("Email"); rk=st.selectbox("Kota",["Surabaya","Jakarta","Bandung","Malang","Semarang","Lainnya"])
                rp=st.text_input("Password",type="password"); rp2=st.text_input("Konfirmasi Password",type="password")
                if st.form_submit_button("Daftar Sekarang",use_container_width=True):
                    if not all([rn,ru,rp]): st.error("Nama, username, dan password wajib diisi.")
                    elif rp!=rp2: st.error("Password tidak cocok.")
                    elif ru in st.session_state.users_db: st.error("Username sudah digunakan.")
                    else:
                        st.session_state.users_db[ru]={"password":rp,"name":rn,"email":re,"kota":rk,
                            "profile_done":False,"age":None,"goal":None,"habit":None,"dietary":None,
                            "registered_at":datetime.now().strftime("%Y-%m-%d %H:%M")}
                        st.success(f"✅ Akun '{ru}' berhasil dibuat! Silakan login.")
        with ta:
            with st.form("af"):
                au=st.text_input("Username Admin"); ap=st.text_input("Password",type="password")
                if st.form_submit_button("Masuk sebagai Admin",use_container_width=True):
                    if st.session_state.admin_users.get(au)==ap:
                        st.session_state.update({"logged_in":True,"role":"admin","current_user":au})
                        st.rerun()
                    else: st.error("Credentials salah. (admin / kwacis2025)")
        st.markdown(f"<p style='text-align:center;color:{LG};font-size:.8rem;margin-top:1.5rem;'>© 2025 Kwacis Cookies · AI-Powered Platform</p>",unsafe_allow_html=True)

def onboarding_page():
    u=st.session_state.current_user; ud=st.session_state.users_db[u]
    st.markdown(f"<h2>👋 Halo, {ud['name']}! Kenalkan dirimu</h2>",unsafe_allow_html=True)
    st.markdown('<div class="info">🤖 <b>Isi sekali saja!</b> Jawaban ini digunakan AI untuk merekomendasikan produk terbaik selamanya.</div>',unsafe_allow_html=True)
    with st.form("ob"):
        c1,c2=st.columns(2)
        with c1:
            age=st.number_input("Usia Anda",10,80,25)
            goal=st.selectbox("Tujuan kesehatan",["Diet & menurunkan berat badan","Mendukung ibu menyusui / hamil","Menjaga pola makan sehat","Menghindari gluten","Snacking sehat harian","Cari camilan hemat & bergizi","Baru mau coba-coba dulu"])
        with c2:
            habit=st.selectbox("Snack favorit",["Cokelat & manis","Original / gurih","Cake & brownies","Semua suka"])
            dietary=st.selectbox("Pantangan makanan",["Bebas gluten","Rendah gula","Tidak ada","Vegan"])
        if st.form_submit_button("🎯 Simpan & Lihat Rekomendasi",use_container_width=True):
            st.session_state.users_db[u].update({"profile_done":True,"age":age,"goal":goal,"habit":habit,"dietary":dietary})
            st.rerun()

# ══════════════════════════════════════════════
# CUSTOMER MODULE
# ══════════════════════════════════════════════
def customer_module():
    u=st.session_state.current_user; ud=st.session_state.users_db[u]
    if not ud.get("profile_done"): onboarding_page(); return
    menu=st.sidebar.selectbox("Menu",["🏠 Beranda","📦 Katalog Produk","💬 FAQ Chatbot","🛒 Keranjang","📋 Checkout","📍 Lacak Pesanan","📞 Hubungi Kami"])

    # ── BERANDA ──
    if menu=="🏠 Beranda":
        logo_path = "Logo-Kwicee-Cookies.png" if os.path.exists("Logo-Kwicee-Cookies.png") else ("logo.png" if os.path.exists("logo.png") else None)
        if logo_path:
            c_b1, c_b2, c_b3 = st.columns([1, 2, 1])
            with c_b2:
                st.image(logo_path, use_container_width=True)
            st.markdown(f'<div style="background:linear-gradient(135deg,{MG},{LG});border-radius:16px;padding:1.5rem;text-align:center;margin-bottom:1.5rem;"><p style="color:{ACC};font-size:1.1rem;font-weight:600;margin:0;">Gluten-Free · High Fiber · 100% Natural</p><p style="color:{SW};max-width:600px;margin:.5rem auto 0;">Camilan sehat dari biji-bijian premium, bebas gluten, tanpa pengawet.</p></div>',unsafe_allow_html=True)
        else:
            st.markdown(f'<div style="background:linear-gradient(135deg,{MG},{LG});border-radius:16px;padding:2.5rem;text-align:center;margin-bottom:1.5rem;"><div style="font-size:3rem;">🍪</div><h1 style="font-size:2.5rem;margin:0;color:{WH};">KWACIS COOKIES</h1><p style="color:{ACC};font-size:1.1rem;font-weight:600;">Gluten-Free · High Fiber · 100% Natural</p><p style="color:{SW};max-width:600px;margin:.5rem auto 0;">Camilan sehat dari biji-bijian premium, bebas gluten, tanpa pengawet.</p></div>',unsafe_allow_html=True)
        # Promo aktif
        active_promos={pn:pr for pn,pr in st.session_state.promos.items() if pr.get("diskon",0)>0}
        if active_promos:
            st.markdown("<h3>🏷️ Promo Spesial Hari Ini!</h3>",unsafe_allow_html=True)
            pcols=st.columns(min(len(active_promos),3))
            for i,(pn,pr) in enumerate(active_promos.items()):
                p=st.session_state.products.get(pn,{})
                if not p: continue
                harga_asli=p["price"]; harga_disc=harga_efektif(pn)
                with pcols[i%3]:
                    st.markdown(f'<div class="promo-banner"><b>{p["emoji"]} {pn}</b><br><span class="b-r">DISKON {pr["diskon"]}%</span><br><s style="color:#aaa;font-size:.85rem;">{fmt(harga_asli)}</s><br><b style="color:{GLD};font-size:1.1rem;">{fmt(harga_disc)}</b><br><small>s/d {pr.get("berlaku","")}</small></div>',unsafe_allow_html=True)
            st.divider()
        recs=recommend_product(ud["age"],ud["goal"],ud["habit"],ud["dietary"])
        st.markdown(f"<h3>🎯 Rekomendasi untukmu, {ud['name']}!</h3>",unsafe_allow_html=True)
        cols=st.columns(len(recs))
        for i,pn in enumerate(recs):
            p=st.session_state.products.get(pn,{})
            if not p: continue
            with cols[i]:
                disc=st.session_state.promos.get(pn,{}).get("diskon",0)
                hef=harga_efektif(pn)
                disc_html=f'<span class="b-r">-{disc}%</span>&nbsp;' if disc>0 else ""
                img_path = p.get("image", "")
                if img_path and os.path.exists(img_path):
                    st.markdown(f'<div class="card" style="text-align:center;padding-bottom:0;">', unsafe_allow_html=True)
                    st.image(img_path, use_container_width=True)
                    st.markdown(f'<div class="card-title" style="margin-top:1rem;">{pn}</div><p style="color:{GLD};font-weight:700;font-size:1.1rem;">{disc_html}{fmt(hef)}</p><p style="font-size:.85rem;">{p["desc"]}</p>{"&nbsp;".join([f"<span class=\"b-g\">{b}</span>" for b in p["benefits"]])}</div>',unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="card" style="text-align:center;"><div style="font-size:2.5rem;">{p["emoji"]}</div><div class="card-title">{pn}</div><p style="color:{GLD};font-weight:700;font-size:1.1rem;">{disc_html}{fmt(hef)}</p><p style="font-size:.85rem;">{p["desc"]}</p>{"&nbsp;".join([f"<span class=\"b-g\">{b}</span>" for b in p["benefits"]])}</div>',unsafe_allow_html=True)
        st.divider()
        st.markdown("<h3>💚 Kenapa Pilih Kwacis?</h3>",unsafe_allow_html=True)
        cols4=st.columns(4)
        for col,icon,title,desc in[(cols4[0],"🌾","Bebas Gluten","Tepung mocaf ramah pencernaan"),(cols4[1],"🌱","100% Natural","Pemanis alami, tanpa pengawet"),(cols4[2],"💪","Tinggi Serat","Kenyang lebih lama"),(cols4[3],"🔬","Teruji Lab","Kualitas terjamin")]:
            with col: st.markdown(f'<div class="card" style="text-align:center;"><div style="font-size:2rem;">{icon}</div><b>{title}</b><br><small>{desc}</small></div>',unsafe_allow_html=True)
        st.markdown("<h3>⭐ Testimoni</h3>",unsafe_allow_html=True)
        c1,c2=st.columns(2)
        for i,t in enumerate(TESTIMONIALS):
            with [c1,c2][i%2]: st.markdown(f'<div class="card"><b>{t["nama"]}</b> · <small>{t["kota"]}</small> {stars(t["rating"])}<br><em style="font-size:.9rem;">"{t["teks"]}"</em></div>',unsafe_allow_html=True)

    # ── KATALOG ──
    elif menu=="📦 Katalog Produk":
        st.markdown("<h2>📦 Katalog Produk</h2>",unsafe_allow_html=True)
        active_promos={pn:pr for pn,pr in st.session_state.promos.items() if pr.get("diskon",0)>0}
        if active_promos:
            st.markdown('<div class="promo-banner">🏷️ <b>Ada promo aktif!</b> Cek produk dengan badge diskon di bawah ini.</div>',unsafe_allow_html=True)
        ft=st.selectbox("Filter Kategori",["Semua","cookies","brownies","cake"])
        st.divider()
        for pn,p in st.session_state.products.items():
            if not p.get("active",True): continue
            if ft!="Semua" and p["type"]!=ft: continue
            disc=st.session_state.promos.get(pn,{}).get("diskon",0)
            hef=harga_efektif(pn)
            c1,c2=st.columns([1,3])
            with c1:
                img_path = p.get("image", "")
                if img_path and os.path.exists(img_path):
                    st.image(img_path, use_container_width=True)
                else:
                    st.markdown(f'<div style="font-size:4rem;text-align:center;">{p["emoji"]}</div>',unsafe_allow_html=True)
            with c2:
                disc_badge=f'&nbsp;<span class="b-r">DISKON {disc}%</span>' if disc>0 else ""
                harga_html=f'<s style="color:#aaa;font-size:.9rem;">{fmt(p["price"])}</s> <b style="color:{GLD};font-size:1.2rem;">{fmt(hef)}</b>' if disc>0 else f'<b style="color:{GLD};font-size:1.2rem;">{fmt(hef)}</b>'
                st.markdown(f"**{pn}**{disc_badge}",unsafe_allow_html=True)
                st.markdown(harga_html,unsafe_allow_html=True)
                st.markdown(p["desc"])
                st.markdown("&nbsp;".join([f'<span class="b-g">{b}</span>' for b in p["benefits"]]),unsafe_allow_html=True)
                qty=st.number_input("Jumlah",0,p["stock"],0,key=f"qty_{pn}")
                if qty>0 and st.button(f"🛒 Tambah ke Keranjang",key=f"add_{pn}"):
                    st.session_state.cart[pn]=st.session_state.cart.get(pn,0)+qty
                    st.success(f"✅ {qty}x {pn} ditambahkan!")
            st.divider()

    # ── FAQ ──
    elif menu=="💬 FAQ Chatbot":
        st.markdown("<h2>💬 FAQ Chatbot Kwacis</h2>",unsafe_allow_html=True)
        st.markdown('<div class="info">🤖 <b>AI FAQ Agent</b> — Tanya apapun tentang produk Kwacis!</div>',unsafe_allow_html=True)
        st.markdown("<h4>Pertanyaan Umum:</h4>",unsafe_allow_html=True)
        for i,faq in enumerate(FAQ_DATA):
            key=f"faq_{i}"
            if key not in st.session_state: st.session_state[key]=False
            lbl=("🔽 " if st.session_state[key] else "▶️ ")+faq["q"]
            if st.button(lbl,key=f"fb_{i}",use_container_width=True):
                st.session_state[key]=not st.session_state[key]; st.rerun()
            if st.session_state[key]:
                st.markdown(f'<div class="bg"><p style="margin:0;">{faq["a"]}</p></div>',unsafe_allow_html=True)
        st.divider()
        user_q=st.text_input("Ketik pertanyaanmu...",placeholder="Contoh: Apakah Kwacis aman untuk penderita diabetes?")
        if st.button("Kirim") and user_q:
            import time; time.sleep(0.5)
            ql=user_q.lower()
            ans=next((f["a"] for f in FAQ_DATA if any(w in ql for w in f["q"].lower().split()[:3])),None)
            if not ans:
                if "diabetes" in ql or "gula darah" in ql: ans="Kwacis menggunakan gula palem dengan indeks glikemik lebih rendah. Namun untuk penderita diabetes, konsultasikan dulu dengan dokter."
                elif "vegan" in ql: ans="Sebagian produk Kwacis sudah vegan-friendly. Hubungi tim kami untuk info produk spesifik."
                else: ans="Terima kasih! Tim Kwacis akan segera membalas melalui WhatsApp."
            st.markdown(f'<div class="info">🤖 <b>Kwacis AI:</b><br><br>{ans}</div>',unsafe_allow_html=True)

    # ── KERANJANG ──
    elif menu=="🛒 Keranjang":
        st.markdown("<h2>🛒 Keranjang Belanja</h2>",unsafe_allow_html=True)
        if not st.session_state.cart:
            st.markdown('<div class="card" style="text-align:center;"><p style="font-size:2rem;">🛒</p><p>Keranjang masih kosong.</p></div>',unsafe_allow_html=True)
        else:
            total=0
            for pn,qty in list(st.session_state.cart.items()):
                p=st.session_state.products.get(pn,{})
                if not p: continue
                hef=harga_efektif(pn); sub=hef*qty; total+=sub
                disc=st.session_state.promos.get(pn,{}).get("diskon",0)
                c1,c2,c3=st.columns([3,1,1])
                with c1:
                    disc_note=f' <span class="b-r">-{disc}%</span>' if disc>0 else ""
                    st.markdown(f"**{p['emoji']} {pn}**{disc_note}<br><small>{fmt(hef)} × {qty}</small>",unsafe_allow_html=True)
                with c2: st.markdown(f"<b style='color:{GLD};'>{fmt(sub)}</b>",unsafe_allow_html=True)
                with c3:
                    if st.button("🗑️",key=f"del_{pn}"): del st.session_state.cart[pn]; st.rerun()
                st.divider()
            st.markdown(f"<h3>Total: <span style='color:{GLD};'>{fmt(total)}</span></h3>",unsafe_allow_html=True)

    # ── CHECKOUT ──
    elif menu=="📋 Checkout":
        st.markdown("<h2>📋 Checkout</h2>",unsafe_allow_html=True)
        if not st.session_state.cart:
            st.info("Keranjang kosong.")
        else:
            with st.form("co"):
                c1,c2=st.columns(2)
                with c1:
                    cn=st.text_input("Nama Penerima",value=ud["name"])
                    ph=st.text_input("Nomor WhatsApp")
                    cy=st.selectbox("Kota Tujuan",["Surabaya","Jakarta","Bandung","Malang","Semarang","Lainnya"])
                with c2:
                    addr=st.text_area("Alamat Lengkap")
                    pay=st.selectbox("Pembayaran",["Transfer BCA","Transfer Mandiri","QRIS","COD"])
                mtype=next((st.session_state.products[pn]["type"] for pn in st.session_state.cart if pn in st.session_state.products),"cookies")
                wt=sum(st.session_state.cart.values())*0.3
                sr=recommend_shipping(cy,wt,mtype)
                st.markdown(f'<div class="info">🚚 <b>Rekomendasi Pengiriman AI:</b> <b>{sr["kurir"]}</b> · Est. {sr["estimasi"]}<br><small>{sr["alasan"]}</small></div>',unsafe_allow_html=True)
                total=sum(harga_efektif(pn)*q for pn,q in st.session_state.cart.items() if pn in st.session_state.products)
                st.markdown(f"**Total: <span style='color:{GLD};'>{fmt(total)}</span>**",unsafe_allow_html=True)
                if st.form_submit_button("✅ Konfirmasi Pesanan",use_container_width=True):
                    oid=f"ORD{random.randint(10000,99999)}"
                    tgl=datetime.now().strftime("%Y-%m-%d %H:%M")
                    # Simpan order
                    st.session_state.orders.append({"id":oid,"user":u,"nama":cn,"kota":cy,"items":dict(st.session_state.cart),"total":total,"status":"Dikonfirmasi","kurir":sr["kurir"],"tanggal":tgl})
                    # ► INTEGRASI: masukkan ke data penjualan sebagai channel "Website"
                    for pn,qty in st.session_state.cart.items():
                        if pn in st.session_state.products:
                            st.session_state.sales_live.append({"Tanggal":tgl[:10],"Produk":pn,"Qty":qty,"Channel":"Website","Kota":cy,"Revenue":harga_efektif(pn)*qty})
                            # kurangi stok
                            st.session_state.products[pn]["stock"]=max(0,st.session_state.products[pn]["stock"]-qty)
                    st.session_state.cart={}
                    st.success(f"✅ Pesanan {oid} berhasil! Stok diperbarui otomatis.")

    # ── LACAK PESANAN ──
    elif menu=="📍 Lacak Pesanan":
        st.markdown("<h2>📍 Lacak Pesanan</h2>",unsafe_allow_html=True)
        my_orders=[o for o in st.session_state.orders if o.get("user")==u]
        if not my_orders: st.info("Belum ada pesanan.")
        else:
            for o in reversed(my_orders):
                items_html="".join([f"• {pn} ×{qty}<br>" for pn,qty in o["items"].items()])
                st.markdown(f'<div class="card"><div style="display:flex;justify-content:space-between;"><b>🧾 {o["id"]}</b><span class="b-g">{o["status"]}</span></div><small>{o["tanggal"]} · {o["kota"]} · {o["kurir"]}</small><br><br>{items_html}<hr style="border-color:{LG};"><b style="color:{GLD};">Total: {fmt(o["total"])}</b></div>',unsafe_allow_html=True)

    # ── HUBUNGI KAMI ──
    elif menu=="📞 Hubungi Kami":
        st.markdown("<h2>📞 Hubungi Kami</h2>",unsafe_allow_html=True)
        st.markdown(f'<div class="card" style="text-align:center;"><div style="font-size:3rem;">💬</div><h3>Chat langsung dengan tim Kwacis!</h3></div>',unsafe_allow_html=True)
        c1,c2,c3=st.columns([1,2,1])
        with c2:
            st.link_button("💬 Buka WhatsApp Kwacis","https://wa.me/6281234567890",use_container_width=True)
            st.markdown(f'<p style="text-align:center;color:{SW};margin-top:1rem;">📧 kwacis@email.com &nbsp;|&nbsp; 📱 +62 812-3456-7890<br>🕐 Senin–Sabtu, 08.00–20.00 WIB</p>',unsafe_allow_html=True)

# ══════════════════════════════════════════════
# ADMIN MODULE
# ══════════════════════════════════════════════
def admin_module():
    menu=st.sidebar.selectbox("Admin Panel",["📊 Dashboard","🛍️ Data Produk","👥 Customer & Insight","📈 Penjualan & Forecast","📦 Inventory & Restock","🚚 Shipping"])

    # ── DASHBOARD ──
    if menu=="📊 Dashboard":
        st.markdown("<h2>📊 Admin Dashboard</h2>",unsafe_allow_html=True)
        SALES=get_all_sales()
        c1,c2,c3,c4=st.columns(4)
        c1.metric("💰 Total Revenue",fmt(SALES["Revenue"].sum()))
        c2.metric("📦 Total Transaksi",str(len(SALES)))
        c3.metric("👥 Akun Terdaftar",str(len(st.session_state.users_db)))
        c4.metric("🌐 Transaksi Website",str(len(st.session_state.sales_live)))
        st.divider()
        c1,c2=st.columns(2)
        with c1:
            st.markdown("<h4>📈 Revenue per Bulan</h4>",unsafe_allow_html=True)
            m=SALES.copy(); m["Bulan"]=pd.to_datetime(m["Tanggal"]).dt.to_period("M").astype(str)
            st.bar_chart(m.groupby("Bulan")["Revenue"].sum(),color=ACC,height=240)
        with c2:
            st.markdown("<h4>📊 Revenue per Channel</h4>",unsafe_allow_html=True)
            st.bar_chart(SALES.groupby("Channel")["Revenue"].sum(),color=ACC,height=240)
        # Inventory alert di dashboard
        fc_df=compute_forecast(); inv_df=compute_inventory(fc_df)
        kurang=inv_df[inv_df["Status"]=="⚠️ Kurang"]
        mepet=inv_df[inv_df["Status"]=="⚡ Mepet"]
        st.markdown("<h4>⚠️ Peringatan Stok Bahan Baku</h4>",unsafe_allow_html=True)
        if len(kurang)>0 or len(mepet)>0:
            if len(kurang)>0:
                st.markdown(f'<div class="alert">⚠️ <b>{len(kurang)} bahan baku KURANG</b> — tidak cukup untuk memenuhi target produksi 4 minggu ke depan!</div>',unsafe_allow_html=True)
                show_inv=kurang[["Bahan Baku","Stok Sekarang (kg)","Dibutuhkan Produksi (kg)","Saran Beli (kg)","Status"]].reset_index(drop=True)
                st.dataframe(show_inv,use_container_width=True,hide_index=True)
            if len(mepet)>0:
                st.markdown(f'<div class="info">⚡ <b>{len(mepet)} bahan baku MEPET</b> — cukup untuk produksi tapi hampir habis stok cadangan.</div>',unsafe_allow_html=True)
                show_mep=mepet[["Bahan Baku","Stok Sekarang (kg)","Dibutuhkan Produksi (kg)","Saran Beli (kg)","Status"]].reset_index(drop=True)
                st.dataframe(show_mep,use_container_width=True,hide_index=True)
        else:
            st.markdown('<div class="info">✅ Semua stok bahan baku aman untuk target produksi 4 minggu ke depan.</div>',unsafe_allow_html=True)

    # ── DATA PRODUK ──
    elif menu=="🛍️ Data Produk":
        st.markdown("<h2>🛍️ Manajemen Produk</h2>",unsafe_allow_html=True)
        t1,t2,t3=st.tabs(["📋 Daftar & Edit","➕ Tambah Produk","🏷️ Kelola Promo"])

        with t1:
            for pn,p in list(st.session_state.products.items()):
                disc=st.session_state.promos.get(pn,{}).get("diskon",0)
                disc_badge=f'&nbsp;<span class="b-r">PROMO -{disc}%</span>' if disc>0 else ""
                sb='<span class="b-g">Aktif</span>' if p.get("active",True) else '<span class="b-gr">Nonaktif</span>'
                c1,c2,c3,c4=st.columns([3,1,1,1])
                with c1: st.markdown(f"**{p['emoji']} {pn}** {sb}{disc_badge}<br><small>{fmt(p['price'])} &nbsp;|&nbsp; Stok: {p['stock']} pcs</small>",unsafe_allow_html=True)
                with c2:
                    if st.button("✏️ Edit",key=f"ep_{pn}"): st.session_state.edit_product=pn; st.rerun()
                with c3:
                    tl2="🔴 Nonaktif" if p.get("active",True) else "🟢 Aktifkan"
                    if st.button(tl2,key=f"tg_{pn}"):
                        st.session_state.products[pn]["active"]=not p.get("active",True); st.rerun()
                with c4:
                    if st.button("🗑️ Hapus",key=f"dp_{pn}"):
                        del st.session_state.products[pn]
                        if pn in st.session_state.promos: del st.session_state.promos[pn]
                        st.rerun()
                st.divider()
            ep=st.session_state.get("edit_product")
            if ep and ep in st.session_state.products:
                st.markdown(f"<h4>✏️ Edit: {ep}</h4>",unsafe_allow_html=True)
                p=st.session_state.products[ep]
                with st.form("epf"):
                    c1,c2=st.columns(2)
                    with c1:
                        npr=st.number_input("Harga (Rp)",0,5000000,p["price"],step=1000)
                        nst=st.number_input("Stok",0,9999,p["stock"])
                    with c2:
                        ntyp=st.selectbox("Kategori",["cookies","brownies","cake"],index=["cookies","brownies","cake"].index(p["type"]))
                        nem=st.selectbox("Emoji",["🍪","🍫","🟫","🍰","🎂"],index=["🍪","🍫","🟫","🍰","🎂"].index(p.get("emoji","🍪")) if p.get("emoji","🍪") in ["🍪","🍫","🟫","🍰","🎂"] else 0)
                    nds=st.text_area("Deskripsi",p["desc"])
                    nbn=st.text_input("Manfaat (pisah koma)",",".join(p.get("benefits",[])))
                    
                    st.markdown("🖼️ **Gambar Produk** (Opsional)")
                    img_file_edit = st.file_uploader("Upload gambar baru", type=["png","jpg","jpeg"], key=f"img_edit_{ep}")
                    if p.get("image") and os.path.exists(p.get("image")): st.info(f"Gambar saat ini: {p['image']}")
                    
                    if st.form_submit_button("💾 Simpan",use_container_width=True):
                        new_img_path = p.get("image","")
                        if img_file_edit is not None:
                            new_img_path = img_file_edit.name
                            with open(new_img_path, "wb") as f: f.write(img_file_edit.getbuffer())
                        st.session_state.products[ep].update({"price":npr,"stock":nst,"type":ntyp,"emoji":nem,"desc":nds,"benefits":[b.strip() for b in nbn.split(",")], "image":new_img_path})
                        st.session_state.edit_product=None; st.success("✅ Produk diperbarui! Perubahan langsung terlihat di katalog customer."); st.rerun()
                if st.button("❌ Batal"): st.session_state.edit_product=None; st.rerun()

        with t2:
            with st.form("apf"):
                c1,c2=st.columns(2)
                with c1: nn=st.text_input("Nama Produk"); np_=st.number_input("Harga (Rp)",0,5000000,29000,step=1000); ns=st.number_input("Stok Awal",0,9999,10)
                with c2: nt=st.selectbox("Kategori",["cookies","brownies","cake"]); nem2=st.selectbox("Emoji",["🍪","🍫","🟫","🍰","🎂"])
                nd=st.text_area("Deskripsi"); nb=st.text_input("Manfaat (pisah koma)","Bebas Gluten,Tinggi Serat")
                
                st.markdown("🖼️ **Gambar Produk** (Opsional)")
                img_file_add = st.file_uploader("Upload gambar", type=["png","jpg","jpeg"], key="img_add")
                
                if st.form_submit_button("➕ Tambah Produk",use_container_width=True):
                    if nn.strip():
                        new_img_path = ""
                        if img_file_add is not None:
                            new_img_path = img_file_add.name
                            with open(new_img_path, "wb") as f: f.write(img_file_add.getbuffer())
                        st.session_state.products[nn.strip()]={"price":np_,"stock":ns,"type":nt,"desc":nd,"benefits":[b.strip() for b in nb.split(",")],"emoji":nem2,"active":True,"diskon":0, "image":new_img_path}
                        st.success(f"✅ '{nn}' ditambahkan dan langsung muncul di katalog!")
                    else: st.error("Nama produk wajib diisi.")

        with t3:
            st.markdown('<div class="info">🏷️ Promo aktif akan langsung muncul di beranda & katalog customer dengan badge diskon.</div>',unsafe_allow_html=True)
            with st.form("prf"):
                pp=st.selectbox("Pilih Produk",list(st.session_state.products.keys()))
                pct=st.slider("Diskon (%)",0,70,10)
                pend=st.date_input("Berlaku Hingga")
                if st.form_submit_button("🏷️ Simpan Promo",use_container_width=True):
                    if pct==0:
                        if pp in st.session_state.promos: del st.session_state.promos[pp]
                        st.success(f"✅ Promo untuk {pp} dihapus.")
                    else:
                        st.session_state.promos[pp]={"diskon":pct,"berlaku":str(pend)}
                        st.success(f"✅ Promo {pct}% untuk {pp} aktif s/d {pend}! Sudah tampil di katalog customer.")
            if st.session_state.promos:
                st.markdown("<h4>Promo Aktif Saat Ini:</h4>",unsafe_allow_html=True)
                for pn,pr in st.session_state.promos.items():
                    p=st.session_state.products.get(pn,{})
                    if p:
                        st.markdown(f'<div class="promo-banner">{p.get("emoji","🍪")} <b>{pn}</b> — <span class="b-r">-{pr["diskon"]}%</span> &nbsp; <small>s/d {pr.get("berlaku","")}</small><br><small>Harga normal: {fmt(p["price"])} → Harga diskon: {fmt(harga_efektif(pn))}</small></div>',unsafe_allow_html=True)

    # ── CUSTOMER & INSIGHT ──
    elif menu=="👥 Customer & Insight":
        st.markdown("<h2>👥 Customer Intelligence</h2>",unsafe_allow_html=True)
        t1,t2,t3,t4,t5=st.tabs(["🔐 Data Akun","🌐 Semua Customer","🧠 Segmentasi AI","📍 Regional","⚠️ Churn"])

        # ── TAB 1: DATA AKUN (username, password, email, dst) ──
        with t1:
            st.markdown("<h4>🔐 Data Akun Terdaftar di Website</h4>",unsafe_allow_html=True)
            st.markdown('<div class="info">Data ini hanya berisi pelanggan yang mendaftar akun di website Kwacis, termasuk informasi login dan profil mereka.</div>',unsafe_allow_html=True)
            if not st.session_state.users_db:
                st.info("Belum ada akun yang terdaftar.")
            else:
                rows=[{"Username":un,"Nama":ud2.get("name",""),"Email":ud2.get("email",""),
                       "Kota":ud2.get("kota",""),"Password":"••••••",
                       "Profil":"✅ Lengkap" if ud2.get("profile_done") else "⏳ Belum",
                       "Tujuan Kesehatan":ud2.get("goal","-") or "-",
                       "Snack Fav":ud2.get("habit","-") or "-",
                       "Pantangan":ud2.get("dietary","-") or "-",
                       "Daftar":ud2.get("registered_at","-")}
                      for un,ud2 in st.session_state.users_db.items()]
                st.dataframe(pd.DataFrame(rows),use_container_width=True,hide_index=True)
                st.divider()
                c1,c2=st.columns(2)
                with c1:
                    st.markdown("<h5>🔑 Reset Password</h5>",unsafe_allow_html=True)
                    with st.form("rspw"):
                        sel_u=st.selectbox("Pilih akun",list(st.session_state.users_db.keys()),key="rsp_sel")
                        npw=st.text_input("Password baru",type="password")
                        if st.form_submit_button("Reset Password"):
                            if npw: st.session_state.users_db[sel_u]["password"]=npw; st.success(f"✅ Password {sel_u} direset!")
                            else: st.error("Password baru tidak boleh kosong.")
                with c2:
                    st.markdown("<h5>🗑️ Hapus Akun</h5>",unsafe_allow_html=True)
                    du=st.selectbox("Pilih akun",list(st.session_state.users_db.keys()),key="del_u_sel")
                    if st.button("🗑️ Hapus Akun",key="del_u_btn"):
                        del st.session_state.users_db[du]; st.success(f"✅ Akun '{du}' dihapus!"); st.rerun()

        # ── TAB 2: SEMUA CUSTOMER (gabungan) ──
        with t2:
            st.markdown("<h4>🌐 Data Semua Customer (Gabungan Semua Channel)</h4>",unsafe_allow_html=True)
            st.markdown('<div class="info">Data ini menggabungkan pelanggan dari <b>website, Shopee, WhatsApp, Offline Store, dan Instagram</b> — sumber utama insight segmentasi dan pemasaran.</div>',unsafe_allow_html=True)
            df_all=build_all_customers()
            c1,c2,c3=st.columns(3)
            c1.metric("👥 Total Customer",len(df_all))
            c2.metric("🌐 Website",len(df_all[df_all["Sumber"]=="Website"]))
            c3.metric("🛒 Marketplace & Lainnya",len(df_all[df_all["Sumber"]!="Website"]))
            st.dataframe(df_all.reset_index(drop=True),use_container_width=True,hide_index=True)

        # ── TAB 3: SEGMENTASI AI ──
        with t3:
            df_all=build_all_customers()
            total_all=len(df_all)
            seg_counts=df_all["Segmen"].value_counts().reset_index(); seg_counts.columns=["Segmen","Jumlah"]
            st.markdown(f'<div class="info">🧠 <b>Segmentasi AI (Rule-Based Clustering)</b> — Dianalisis dari <b>{total_all} customer</b> lintas semua channel. Segmen ditentukan berdasarkan tujuan kesehatan, pola belanja, usia, dan pantangan makanan.<br><small>Segmen: <b>Ibu & Anak</b> · <b>Health Conscious</b> · <b>Price Sensitive</b> · <b>Coba-Coba</b> · <b>Pembeli Rutin</b></small></div>',unsafe_allow_html=True)
            st.markdown("<br>",unsafe_allow_html=True)
            cols3=st.columns(3)
            for i,(_,row) in enumerate(seg_counts.iterrows()):
                meta=SEG_META.get(row["Segmen"],SEG_META["Tidak diketahui"])
                pct=round(row["Jumlah"]/total_all*100)
                with cols3[i%3]:
                    st.markdown(f'<div class="card"><div style="font-size:2rem;text-align:center;">{meta["icon"]}</div><div class="card-title" style="text-align:center;">{row["Segmen"]}</div><p style="text-align:center;"><span class="b-g">{row["Jumlah"]} orang</span> &nbsp;<span class="b-gr">{pct}%</span></p><p style="font-size:.82rem;">{meta["desc"]}</p><p style="font-size:.8rem;color:{GLD};">💡 {meta["saran"]}</p></div>',unsafe_allow_html=True)
            st.divider()
            st.markdown("<h4>🔍 Detail per Segmen</h4>",unsafe_allow_html=True)
            ps=st.selectbox("Pilih segmen:",["Semua"]+seg_counts["Segmen"].tolist())
            dt=df_all if ps=="Semua" else df_all[df_all["Segmen"]==ps]
            st.markdown(f"<small>Menampilkan <b>{len(dt)}</b> customer</small>",unsafe_allow_html=True)
            st.dataframe(dt.reset_index(drop=True),use_container_width=True,hide_index=True)
            st.divider()
            st.markdown("<h4>📊 Distribusi Segmen vs Channel</h4>",unsafe_allow_html=True)
            c1,c2=st.columns(2)
            with c1: st.bar_chart(seg_counts.set_index("Segmen")["Jumlah"],color=ACC,height=250)
            with c2:
                sc=df_all["Sumber"].value_counts().reset_index(); sc.columns=["Sumber","Jumlah"]
                st.bar_chart(sc.set_index("Sumber")["Jumlah"],color=GLD,height=250)

        with t4:
            SALES=get_all_sales()
            st.markdown("<h4>📍 Produk Terlaris per Kota</h4>",unsafe_allow_html=True)
            cp=SALES.groupby(["Kota","Produk"])["Qty"].sum().reset_index()
            tc=cp.loc[cp.groupby("Kota")["Qty"].idxmax()].reset_index(drop=True)
            st.dataframe(tc,use_container_width=True,hide_index=True)
            st.bar_chart(SALES.groupby("Kota")["Revenue"].sum(),color=ACC)

        with t5:
            st.markdown('<div class="alert">⚠️ <b>Churn Detection</b> — Pelanggan yang tidak beli lebih dari 60 hari.</div>',unsafe_allow_html=True)
            np.random.seed(7)
            fd=pd.DataFrame({"Username":[f"user{i}" for i in range(1,21)],"Nama":[f"Pelanggan {i}" for i in range(1,21)],"Hari Sejak Beli":np.random.randint(5,180,20),"Total Pembelian (Rp)":np.random.randint(50000,2000000,20)})
            ch=fd[fd["Hari Sejak Beli"]>60]
            st.metric("⚠️ Risiko Churn",len(ch))
            st.dataframe(ch.reset_index(drop=True),use_container_width=True,hide_index=True)
            if st.button("📤 Kirim Promo Re-Engagement"): st.success(f"✅ Promo dikirim ke {len(ch)} pelanggan!")

    # ── PENJUALAN & FORECAST ──
    elif menu=="📈 Penjualan & Forecast":
        st.markdown("<h2>📈 Data Penjualan & Demand Forecast</h2>",unsafe_allow_html=True)
        SALES=get_all_sales()
        t1,t2=st.tabs(["📊 Data Penjualan","🔮 Demand Forecast"])

        with t1:
            c1,c2=st.columns(2)
            with c1: chf=st.multiselect("Channel",SALES["Channel"].unique().tolist(),default=SALES["Channel"].unique().tolist())
            with c2: cyf=st.multiselect("Kota",SALES["Kota"].unique().tolist(),default=SALES["Kota"].unique().tolist())
            fil=SALES[(SALES["Channel"].isin(chf))&(SALES["Kota"].isin(cyf))]
            c1,c2,c3=st.columns(3)
            c1.metric("Total Revenue",fmt(fil["Revenue"].sum()))
            c2.metric("Total Qty Terjual",str(fil["Qty"].sum()))
            c3.metric("Transaksi via Website",str(len(st.session_state.sales_live)))
            st.markdown("<h4>Penjualan per Produk</h4>",unsafe_allow_html=True)
            st.bar_chart(fil.groupby("Produk")["Qty"].sum(),color=ACC,height=220)
            st.markdown("<h4>Penjualan per Channel</h4>",unsafe_allow_html=True)
            st.bar_chart(fil.groupby("Channel")["Revenue"].sum(),color=GLD,height=200)
            st.dataframe(fil.head(60).reset_index(drop=True),use_container_width=True,hide_index=True)

        with t2:
            st.markdown(f'<div class="info">🔮 <b>Demand Forecast Otomatis</b> — Sistem membaca tren penjualan aktual (termasuk transaksi website) sendiri. Tidak ada angka yang diisi manual.<br><small>Metode: rata-rata penjualan 4 minggu terakhir + deteksi tren naik/turun + cadangan 10%.</small></div>',unsafe_allow_html=True)
            fc_df=compute_forecast()
            c1,c2,c3=st.columns(3)
            c1.metric("📦 Total Perkiraan Terjual",f"{int(fc_df['Perkiraan Terjual 4 Minggu'].sum())} pcs")
            c2.metric("🏭 Total Target Produksi",f"{int(fc_df['Target Produksi (+ cadangan 10%)'].sum())} pcs")
            c3.metric("📈 Produk Tren Naik",f"{len(fc_df[fc_df['Tren Penjualan (%)']>5])} produk")
            st.divider()
            st.markdown("<h4>📊 Rincian Forecast per Produk</h4>",unsafe_allow_html=True)
            for _,row in fc_df.iterrows():
                tr=row["Tren Penjualan (%)"]
                tic="📈" if tr>5 else ("📉" if tr<-5 else "➡️")
                tb=f'<span class="b-g">{tic} +{tr:.1f}%</span>' if tr>=0 else f'<span class="b-r">{tic} {tr:.1f}%</span>'
                c1,c2,c3,c4=st.columns([3,1,1,1])
                with c1: st.markdown(f"**{row['Produk']}**")
                with c2: st.markdown(f"<small>Rata-rata/minggu<br><b>{row['Rata-rata Terjual/Minggu']}</b></small>",unsafe_allow_html=True)
                with c3: st.markdown(f"<small>Tren<br>{tb}</small>",unsafe_allow_html=True)
                with c4: st.markdown(f"<small>Target Produksi<br><b style='color:{GLD};'>{row['Target Produksi (+ cadangan 10%)']} pcs</b></small>",unsafe_allow_html=True)
                st.progress(min(float(row["Rata-rata Terjual/Minggu"])/60,1.0))
                st.divider()
            st.markdown("<h4>📉 Grafik Tren Mingguan</h4>",unsafe_allow_html=True)
            sp=st.selectbox("Pilih Produk",fc_df["Produk"].tolist(),key="tsel")
            ps2=SALES[SALES["Produk"]==sp].copy()
            ps2["Tanggal"]=pd.to_datetime(ps2["Tanggal"])
            wk=ps2.set_index("Tanggal").resample("W")["Qty"].sum().reset_index()
            wk.columns=["Minggu","Total Terjual"]
            if not wk.empty: st.line_chart(wk.set_index("Minggu"),color=ACC,height=220)
            st.markdown("<h4>📋 Tabel Lengkap</h4>",unsafe_allow_html=True)
            st.dataframe(fc_df.reset_index(drop=True),use_container_width=True,hide_index=True)

    # ── INVENTORY & RESTOCK ──
    elif menu=="📦 Inventory & Restock":
        st.markdown("<h2>📦 Inventory & Restock</h2>",unsafe_allow_html=True)
        fc_df=compute_forecast(); inv_df=compute_inventory(fc_df)
        t1,t2,t3=st.tabs(["📊 Status Stok","✏️ Kelola Bahan Baku","📋 Purchase Orders"])

        # ── STATUS STOK ──
        with t1:
            st.markdown(f'<div class="info">🤖 <b>Inventory AI</b> — Kebutuhan bahan baku dihitung otomatis dari target produksi (hasil forecast). <b>Stok Cadangan Aman</b> = jumlah minimal yang harus selalu ada di gudang, tidak boleh habis dipakai produksi.<br><small>📅 <b>Saran beli dihitung untuk memenuhi produksi 4 minggu ke depan</b> + stok cadangan aman. Lakukan restock setiap awal bulan.</small></div>',unsafe_allow_html=True)
            aa=(inv_df["Status"]=="✅ Aman").sum()
            mep=(inv_df["Status"]=="⚡ Mepet").sum()
            ku=(inv_df["Status"]=="⚠️ Kurang").sum()
            est_cost=float((inv_df["Saran Beli (kg)"]*inv_df["Harga/kg"]).sum())
            c1,c2,c3,c4=st.columns(4)
            c1.metric("✅ Aman",int(aa)); c2.metric("⚡ Mepet",int(mep)); c3.metric("⚠️ Kurang",int(ku)); c4.metric("💰 Est. Biaya Beli",fmt(est_cost))
            st.divider()
            for _,row in inv_df.iterrows():
                pct=min(float(row["Stok Sekarang (kg)"])/max(float(row["Dibutuhkan Produksi (kg)"]+row["Stok Cadangan Aman (kg)"]),0.01),1.0)
                if row["Status"]=="✅ Aman": bh='<span class="b-g">✅ Aman</span>'
                elif row["Status"]=="⚡ Mepet": bh='<span class="b-gd">⚡ Mepet</span>'
                else: bh='<span class="b-r">⚠️ Kurang</span>'
                c1,c2=st.columns([3,1])
                with c1:
                    st.markdown(f"**{row['Bahan Baku']}** {bh}",unsafe_allow_html=True)
                    st.markdown(f"<small>Stok sekarang: <b>{row['Stok Sekarang (kg)']} kg</b> &nbsp;·&nbsp; Butuh produksi: <b>{row['Dibutuhkan Produksi (kg)']} kg</b> &nbsp;·&nbsp; Cadangan aman: {row['Stok Cadangan Aman (kg)']} kg</small>",unsafe_allow_html=True)
                    st.progress(float(pct))
                with c2:
                    if row["Saran Beli (kg)"]>0:
                        est=row["Saran Beli (kg)"]*row["Harga/kg"]
                        st.markdown(f"<b style='color:{GLD};'>Beli: {row['Saran Beli (kg)']} kg</b><br><small>≈ {fmt(est)}</small>",unsafe_allow_html=True)
                    else:
                        st.markdown(f"<small style='color:{ACC};'>Stok cukup ✓</small>",unsafe_allow_html=True)
                st.divider()
            if ku>0:
                st.markdown(f'<div class="alert">⚠️ <b>{int(ku)} bahan baku perlu segera dibeli</b> agar produksi 4 minggu ke depan bisa berjalan!</div>',unsafe_allow_html=True)
                if st.button("📤 Buat PO Otomatis dari Forecast",use_container_width=True,key="auto_po"):
                    need=inv_df[inv_df["Saran Beli (kg)"]>0]
                    new_po={"po_id":f"PO{random.randint(10000,99999)}","tanggal":datetime.now().strftime("%Y-%m-%d %H:%M"),
                            "type":"Otomatis (AI Forecast)",
                            "items":{row["Bahan Baku"]:row["Saran Beli (kg)"] for _,row in need.iterrows()},
                            "total_est":float((need["Saran Beli (kg)"]*need["Harga/kg"]).sum()),
                            "status":"Pending","catatan":"Auto-generated dari AI Forecast"}
                    st.session_state.purchase_orders.append(new_po)
                    st.success(f"✅ PO {new_po['po_id']} dibuat! Cek tab Purchase Orders.")

        # ── KELOLA BAHAN BAKU (CRUD) ──
        with t2:
            st.markdown("<h4>📋 Daftar Bahan Baku</h4>",unsafe_allow_html=True)
            for ing,data in list(st.session_state.ingredients.items()):
                c1,c2,c3=st.columns([4,1,1])
                with c1: st.markdown(f"**{ing}** &nbsp; Stok: <b style='color:{ACC};'>{data['stock_kg']} kg</b> &nbsp;·&nbsp; Cadangan Aman: {data['stok_aman_kg']} kg &nbsp;·&nbsp; {fmt(data.get('price_per_kg',0))}/kg",unsafe_allow_html=True)
                with c2:
                    if st.button("✏️ Edit",key=f"ei_{ing}"): st.session_state.edit_ing=ing; st.rerun()
                with c3:
                    if st.button("🗑️ Hapus",key=f"di_{ing}"):
                        del st.session_state.ingredients[ing]; st.rerun()
                st.divider()

            ei=st.session_state.get("edit_ing")
            if ei and ei in st.session_state.ingredients:
                st.markdown(f"<h4>✏️ Edit: {ei}</h4>",unsafe_allow_html=True)
                d=st.session_state.ingredients[ei]
                with st.form("eif"):
                    c1,c2=st.columns(2)
                    with c1:
                        ns=st.number_input("Stok Sekarang (kg)",0.0,9999.0,float(d["stock_kg"]),step=0.1,help="Stok fisik yang ada di gudang saat ini")
                        nm=st.number_input("Stok Cadangan Aman (kg)",0.0,999.0,float(d["stok_aman_kg"]),step=0.1,help="Jumlah minimal yang harus selalu ada, tidak boleh habis dipakai produksi")
                    with c2:
                        np2=st.number_input("Harga Beli/kg (Rp)",0,9999999,int(d.get("price_per_kg",0)),step=1000)
                    if st.form_submit_button("💾 Simpan",use_container_width=True):
                        st.session_state.ingredients[ei].update({"stock_kg":ns,"stok_aman_kg":nm,"price_per_kg":np2})
                        st.session_state.edit_ing=None; st.success(f"✅ {ei} diperbarui! Status stok otomatis diperbarui."); st.rerun()
                if st.button("❌ Batal",key="cancel_ei"): st.session_state.edit_ing=None; st.rerun()

            st.divider()
            st.markdown("<h4>➕ Tambah Bahan Baku Baru</h4>",unsafe_allow_html=True)
            with st.form("aif"):
                c1,c2=st.columns(2)
                with c1: ni=st.text_input("Nama Bahan Baku"); nsk=st.number_input("Stok Awal (kg)",0.0,9999.0,1.0,step=0.1)
                with c2: nmk=st.number_input("Cadangan Aman (kg)",0.0,999.0,1.0,step=0.1,help="Jumlah minimal yang harus selalu tersedia"); npk=st.number_input("Harga/kg (Rp)",0,9999999,50000,step=1000)
                if st.form_submit_button("➕ Tambah",use_container_width=True):
                    if ni.strip():
                        st.session_state.ingredients[ni.strip()]={"stock_kg":nsk,"stok_aman_kg":nmk,"price_per_kg":npk}
                        st.success(f"✅ '{ni}' ditambahkan!")
                    else: st.error("Nama wajib diisi.")

            st.divider()
            st.markdown("<h4>📥 Catat Terima Barang (Restock Manual)</h4>",unsafe_allow_html=True)
            st.markdown('<div class="info">Setelah barang datang dari supplier, tambahkan stok di sini. Status otomatis berubah jadi Aman jika sudah cukup.</div>',unsafe_allow_html=True)
            with st.form("usf"):
                c1,c2=st.columns(2)
                with c1:
                    si=st.selectbox("Bahan Baku",list(st.session_state.ingredients.keys()))
                    ak=st.number_input("Jumlah Diterima (kg)",0.0,9999.0,5.0,step=0.1)
                with c2:
                    sp_name=st.text_input("Nama Supplier (opsional)")
                    tgl_terima=st.date_input("Tanggal Terima")
                if st.form_submit_button("📥 Tambah Stok",use_container_width=True):
                    st.session_state.ingredients[si]["stock_kg"]+=ak
                    new_stok=st.session_state.ingredients[si]["stock_kg"]
                    aman=st.session_state.ingredients[si]["stok_aman_kg"]
                    status_baru="✅ Aman" if new_stok>=aman else "⚠️ Masih Kurang"
                    st.success(f"✅ Stok {si} bertambah {ak} kg → Total: {new_stok} kg | Status: {status_baru}")
                    st.rerun()

        # ── PURCHASE ORDERS ──
        with t3:
            st.markdown("<h5>➕ Buat PO Manual</h5>",unsafe_allow_html=True)
            with st.form("mpof"):
                c1,c2=st.columns(2)
                with c1: sip=st.selectbox("Bahan Baku",list(st.session_state.ingredients.keys())); qpo=st.number_input("Jumlah (kg)",0.1,9999.0,5.0,step=0.1)
                with c2: sup=st.text_input("Nama Supplier"); tgld=st.date_input("Target Pengiriman")
                if st.form_submit_button("📋 Buat PO Manual",use_container_width=True):
                    hrg=st.session_state.ingredients[sip].get("price_per_kg",0)
                    npo={"po_id":f"PO{random.randint(10000,99999)}","tanggal":datetime.now().strftime("%Y-%m-%d %H:%M"),"type":"Manual",
                         "items":{sip:qpo},"total_est":qpo*hrg,"status":"Pending","catatan":f"{sup} · Target: {tgld}"}
                    st.session_state.purchase_orders.append(npo); st.success(f"✅ PO {npo['po_id']} dibuat!")
            st.divider()
            if not st.session_state.purchase_orders:
                st.info("Belum ada Purchase Order.")
            else:
                for i,po in enumerate(st.session_state.purchase_orders):
                    c1,c2,c3=st.columns([3,1,1])
                    with c1:
                        items_str=", ".join([f"{k}: {v} kg" for k,v in po["items"].items()])
                        st.markdown(f"**{po['po_id']}** · {po['type']}<br><small>{po['tanggal']} · {items_str}</small><br><small>Est: {fmt(po['total_est'])} · {po.get('catatan','')}</small>",unsafe_allow_html=True)
                    with c2:
                        sb2='<span class="b-g">✅ Selesai</span>' if po["status"]=="Selesai" else f'<span class="b-gd">⏳ {po["status"]}</span>'
                        st.markdown(sb2,unsafe_allow_html=True)
                        if po["status"]!="Selesai":
                            if st.button("✅ Tandai Selesai",key=f"pdo_{i}"):
                                for ing_n,qty_k in po["items"].items():
                                    if ing_n in st.session_state.ingredients:
                                        st.session_state.ingredients[ing_n]["stock_kg"]+=qty_k
                                st.session_state.purchase_orders[i]["status"]="Selesai"
                                st.success("✅ PO selesai! Stok otomatis bertambah."); st.rerun()
                    with c3:
                        if st.button("✏️",key=f"poe_{i}"): st.session_state[f"epo_{i}"]=True
                        if st.button("🗑️",key=f"pod_{i}"): st.session_state.purchase_orders.pop(i); st.rerun()
                    if st.session_state.get(f"epo_{i}",False):
                        with st.form(f"epof_{i}"):
                            ns2=st.selectbox("Status",["Pending","Diproses","Dikirim","Selesai"],index=["Pending","Diproses","Dikirim","Selesai"].index(po["status"]) if po["status"] in ["Pending","Diproses","Dikirim","Selesai"] else 0)
                            nc2=st.text_input("Catatan",po.get("catatan",""))
                            if st.form_submit_button("💾 Simpan"):
                                st.session_state.purchase_orders[i]["status"]=ns2
                                st.session_state.purchase_orders[i]["catatan"]=nc2
                                st.session_state[f"epo_{i}"]=False; st.rerun()
                        if st.button("❌ Batal",key=f"epoc_{i}"): st.session_state[f"epo_{i}"]=False; st.rerun()
                    st.divider()

        st.divider()
        st.markdown("<h4>🤖 Buat PO Otomatis (Dari Forecast AI)</h4>",unsafe_allow_html=True)
        st.markdown('<div class="info">Sistem akan membuat pesanan pembelian otomatis berdasarkan saran perhitungan Forecast AI untuk semua bahan yang stoknya kurang.</div>',unsafe_allow_html=True)
        if st.button("📤 Generate PO Otomatis", use_container_width=True, key="auto_po_global"):
            need=inv_df[inv_df["Saran Beli (kg)"]>0]
            if need.empty:
                st.info("✅ Stok semua bahan baku masih aman. Tidak ada saran beli.")
            else:
                new_po={"po_id":f"PO{random.randint(10000,99999)}","tanggal":datetime.now().strftime("%Y-%m-%d %H:%M"),
                        "type":"Otomatis (AI Forecast)",
                        "items":{row["Bahan Baku"]:row["Saran Beli (kg)"] for _,row in need.iterrows()},
                        "total_est":float((need["Saran Beli (kg)"]*need["Harga/kg"]).sum()),
                        "status":"Pending","catatan":"Auto-generated dari AI Forecast"}
                st.session_state.purchase_orders.append(new_po)
                st.success(f"✅ PO {new_po['po_id']} berhasil dibuat otomatis! Silakan cek di tab Purchase Orders.")

    # ── SHIPPING ──
    elif menu=="🚚 Shipping":
        st.markdown("<h2>🚚 Shipping Recommendation</h2>",unsafe_allow_html=True)
        with st.form("sf"):
            c1,c2,c3=st.columns(3)
            with c1: dest=st.selectbox("Kota Tujuan",["Surabaya","Jakarta","Bandung","Malang","Semarang","Lainnya"])
            with c2: wt=st.number_input("Berat (kg)",0.1,20.0,1.0,step=0.1)
            with c3: pt=st.selectbox("Jenis Produk",["cookies","brownies","cake"])
            if st.form_submit_button("🔍 Cari Rekomendasi",use_container_width=True):
                rec=recommend_shipping(dest,wt,pt)
                st.markdown(f'<div class="card"><div class="card-title">🚚 Rekomendasi Kurir</div><h2 style="color:{GLD};">{rec["kurir"]}</h2><p>⏱️ Estimasi: <b>{rec["estimasi"]}</b></p><p>💡 {rec["alasan"]}</p></div>',unsafe_allow_html=True)

# ══════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════
def render_sidebar():
    with st.sidebar:
        logo_path = "Logo-Kwicee-Cookies.png" if os.path.exists("Logo-Kwicee-Cookies.png") else ("logo.png" if os.path.exists("logo.png") else None)
        if logo_path:
            c_sl1, c_sl2, c_sl3 = st.columns([1, 4, 1])
            with c_sl2:
                st.image(logo_path, use_container_width=True)
            st.markdown(f'<div style="text-align:center;padding:0 0 1.5rem;"><p style="color:{ACC};font-size:.75rem;font-weight:600;letter-spacing:2px;">AI PLATFORM</p></div>',unsafe_allow_html=True)
        else:
            st.markdown(f'<div style="text-align:center;padding:1rem 0 1.5rem;"><div style="font-size:2.5rem;">🍪</div><h2 style="margin:0;font-size:1.4rem;">KWACIS</h2><p style="color:{ACC};font-size:.75rem;font-weight:600;letter-spacing:2px;">AI PLATFORM</p></div>',unsafe_allow_html=True)
        if st.session_state.logged_in:
            u=st.session_state.current_user
            if st.session_state.role=="customer":
                ud2=st.session_state.users_db.get(u,{})
                st.markdown(f'<p style="text-align:center;font-size:.85rem;">👤 <b>{ud2.get("name","")}</b><br><small style="color:{ACC};">@{u}</small></p>',unsafe_allow_html=True)
                if st.session_state.cart:
                    tc=sum(harga_efektif(p)*q for p,q in st.session_state.cart.items() if p in st.session_state.products)
                    st.markdown(f'<p style="text-align:center;color:{GLD};font-size:.9rem;">🛒 {len(st.session_state.cart)} item · {fmt(tc)}</p>',unsafe_allow_html=True)
            else:
                st.markdown(f'<p style="text-align:center;font-size:.85rem;">🔧 <b>Admin</b><br><small style="color:{ACC};">@{u}</small></p>',unsafe_allow_html=True)
            st.divider()
            if st.button("🚪 Keluar",use_container_width=True):
                for k in ["logged_in","role","current_user","cart"]:
                    st.session_state[k]=False if k=="logged_in" else (None if k in ["role","current_user"] else {})
                st.rerun()

render_sidebar()
if not st.session_state.logged_in: auth_page()
elif st.session_state.role=="customer": customer_module()
elif st.session_state.role=="admin": admin_module()