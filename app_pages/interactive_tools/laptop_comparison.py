"""Page 04 — interactive comparison; original scoring unchanged."""
from pathlib import Path
import html
import base64
import pandas as pd
import streamlit as st
from src.components.dashboard import _data
from src.analysis.scoring import calculate_laptop_scores, PASSMARK_MIN_VALID

ASSETS = Path(__file__).resolve().parents[2] / 'assets'

def esc(x):
    return html.escape(str(x), quote=True)

def fmt(x, decimals=0):
    if pd.isna(x): return '—'
    return f'{float(x):,.{decimals}f}'.replace(',', '_').replace('.', ',').replace('_', '.')

def price(x):
    return '—' if pd.isna(x) else 'Rp'+fmt(x/1e6,2)+' jt'

def icon(name):
    paths={'laptop':'<rect x="4" y="4" width="16" height="12" rx="2"/><path d="m4 17-2 4h20l-2-4"/>','scale':'<path d="M12 3v18M5 21h14M3 7h18M6 7l-4 8h8L6 7m12 0-4 8h8l-4-8"/>','star':'<path d="m12 2 3 7 8 1-6 5 2 8-7-4-7 4 2-8-6-5 8-1z"/>','bulb':'<path d="M9 18h6m-5 4h4M8 15a7 7 0 1 1 8 0l-1 3H9z"/>'}
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g fill="none" stroke="#1951FC" stroke-width="1.7" stroke-linejoin="round">{paths[name]}</g></svg>'
    return '<img class="cp-icon" alt="" src="data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()+'"/>'

def kpi(symbol,value,label):
    return f'<div class="cp-kpi"><span>{icon(symbol)}</span><div><b>{esc(value)}</b><small>{esc(label)}</small></div></div>'

def header():
    return '<header class="cp-header"><div><div class="cp-crumb">Explore / Laptop Comparison</div><h1>Laptop <em>Comparison</em></h1><p>Bandingkan harga, spesifikasi, dan nilai relatif dua laptop.</p></div><div class="cp-kpis">'+kpi('laptop','2','Laptop pilihan')+kpi('scale','3','Skor perbandingan')+kpi('star','1','Evaluasi nilai relatif')+'</div></header>'

def laptop_art(color):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 120"><defs><linearGradient id="s" x2="1" y2="1"><stop stop-color="#03195B"/><stop offset="1" stop-color="{color}"/></linearGradient></defs><rect x="43" y="7" width="154" height="91" rx="6" fill="#172944"/><rect x="48" y="12" width="144" height="80" rx="3" fill="url(#s)"/><path d="M48 78 Q99 20 192 60 V92H48" fill="#78B9F9" opacity=".45"/><path d="M48 90 Q120 34 192 75 V92H48" fill="#CBE9FD" opacity=".3"/><path d="M43 98H197L229 111Q230 115 221 116H19Q10 115 11 111Z" fill="#879AB9"/><path d="M102 104H138L144 109H96Z" fill="#DCE7F5"/></svg>'''
    return '<img class="cp-laptop-art" alt="Ilustrasi laptop generik" src="data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()+'"/>'

SCORES=[('Specification Score','specification_score','Rata-rata persentil CPU, GPU, RAM, storage.'),('GPU Proxy Score','gpu_percentile','Rata-rata persentil empat indikator GPU; bukan benchmark.'),('Relative Value Score','relative_value_score','Specification Score dikurangi persentil harga.')]
FIELDS=[('Harga','price',None),('CPU PassMark multi','hasil_passmark',''),('CPU PassMark single','hasil_passmark_tunggal',''),('GPU turbo','turbo_gpu_mhz',' MHz'),('RAM','ram_gb',' GB'),('Storage','penyimpanan_internal_gb',' GB'),('Layar','ukuran_layar_inch',' inci'),('Berat','berat_g',' g'),('Refresh rate','tingkat_penyegaran',' Hz')]

def bar(v,signed=False,color='#1951FC'):
    if pd.isna(v): return '<div class="cp-bar missing"></div>'
    v=float(v); width=min(100,abs(v))/(2 if signed else 1); left=(50-width if v<0 else 50) if signed else 0
    return f'<div class="cp-bar {"signed" if signed else ""}"><i style="left:{left}%;width:{width}%;background:{color}"></i></div>'

def value(v,signed=False):
    return ('+' if signed and pd.notna(v) and v>0 else '')+fmt(v,2)

def verdict(a,b):
    x,y=a.relative_value_score,b.relative_value_score
    if pd.isna(x) or pd.isna(y): return ('Belum dapat menentukan nilai terbaik','Salah satu laptop tidak memiliki skor lengkap. Bandingkan spesifikasi mentah dan harga.','—')
    if round(float(x),2)==round(float(y),2): return ('Nilai relatif setara','Kedua skor sama pada presisi dua desimal. Pertimbangkan kebutuhan dan spesifikasi lain.','0,00')
    winner,loser,label=(a,b,'A') if x>y else (b,a,'B')
    return (f'Laptop {label} unggul pada nilai relatif',f'{winner.nama_laptop} memiliki Relative Value Score lebih tinggi. Ini bukan jaminan performa atau pilihan terbaik untuk semua kebutuhan.',fmt(abs(x-y),2))

def comparison_html(a,b):
    colors=['#1951FC','#78B9F9']; title,desc,diff=verdict(a,b)
    products=''.join(f'<div class="cp-product"><b>Laptop {label}</b>{laptop_art(c)}<strong title="{esc(r.nama_laptop)}">{esc(r.nama_laptop)}</strong><small>{esc(price(r.price))}</small></div>' for label,r,c in zip('AB',[a,b],colors))
    rows=[]
    for label,key,unit in FIELDS:
        vals=[price(r.get(key)) if unit is None else ('—' if pd.isna(r.get(key)) else fmt(r.get(key),1 if key=='ukuran_layar_inch' else 0)+unit) for r in (a,b)]
        rows.append('<tr><th>'+esc(label)+'</th>'+''.join('<td>'+esc(v)+'</td>' for v in vals)+'</tr>')
    score_rows=[]; details=[]
    for name,key,explain in SCORES:
        signed=key=='relative_value_score'; domain='−100 hingga +100' if signed else '0–100'
        score_rows.append('<tr><th>'+esc(name)+'</th>'+''.join(f'<td><b>{value(r[key],signed)}</b>{bar(r[key],signed,c)}</td>' for r,c in zip((a,b),colors))+'</tr>')
        details.append(f'<div class="cp-detail-score"><b>{name}</b><small>{explain}</small><small>Rentang: {domain}</small></div>')
    return f'''<main class="cp-body"><section class="cp-grid"><article class="cp-card"><h2>Ringkasan Perbandingan</h2><div class="cp-products">{products}</div><div class="cp-art-note">Ilustrasi generik, bukan foto model aktual</div><table><thead><tr><th>Aspek</th><th>Laptop A</th><th>Laptop B</th></tr></thead><tbody>{''.join(rows)}</tbody></table></article><article class="cp-card"><h2>Hasil Perbandingan</h2><table class="cp-score-table"><thead><tr><th>Skor</th><th>Laptop A</th><th>Laptop B</th></tr></thead><tbody>{''.join(score_rows)}</tbody></table><div class="cp-verdict"><small>COMPARISON VERDICT</small><h3>{esc(title)}</h3><p>{esc(desc)}</p></div><div class="cp-note">Skor relatif terhadap seluruh dataset, bukan hanya dua laptop pilihan.</div></article><article class="cp-card"><h2>Detail Skor</h2>{''.join(details)}<div class="cp-note">PassMark multi di bawah {PASSMARK_MIN_VALID:,} ditandai missing untuk scoring sesuai aturan sementara proyek. GPU Proxy tidak mengukur FPS atau performa gaming langsung.</div></article></section><section class="cp-bottom"><article class="cp-feature"><div><span>{icon('bulb')} Key Insight</span><h2>{esc(title)}</h2></div><div class="cp-gap"><b>{esc(diff)}</b><small>Selisih Relative Value Score<br/>dalam poin persentil</small></div><div><p>Nilai relatif mempertimbangkan spesifikasi dan posisi harga dalam dataset.</p><a href="laptop-finder" target="_self">Eksplorasi Laptop Finder →</a></div></article><article class="cp-card cp-conclusion"><h2>Kesimpulan</h2><p>Pilih berdasarkan kebutuhan dan anggaran. Skor lebih tinggi bukan berarti seluruh spesifikasi lebih baik.</p></article></section></main>'''

@st.cache_data(show_spinner=False)
def scored_data(df):
    return calculate_laptop_scores(df.reset_index(drop=True))

def render():
    df=scored_data(_data())
    if len(df)<2:
        st.warning('Dataset membutuhkan minimal dua laptop.'); return
    css=(ASSETS/'comparison.css').read_text(encoding='utf-8')
    with st.container(key='comparison-page'):
        st.html(f'<style>{css}</style>'+header())
        with st.container(key='comparison-selectors'):
            left,right=st.columns(2,gap='small')
            names=df.nama_laptop.fillna('Laptop tanpa nama').astype(str).tolist()
            with left:
                i=st.selectbox('Laptop A',range(len(df)),index=0,format_func=lambda j:names[j],key='compare_a')
            with right:
                j=st.selectbox('Laptop B',range(len(df)),index=1,format_func=lambda j:names[j],key='compare_b')
        if i==j:
            st.warning('Pilih dua laptop yang berbeda untuk melihat perbandingan.'); return
        st.html(comparison_html(df.iloc[i],df.iloc[j]))
