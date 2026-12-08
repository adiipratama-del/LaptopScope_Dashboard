"""Page 05 — compact, interactive laptop discovery; scoring stays dataset-wide."""
from pathlib import Path
import base64
import html
import math
import numpy as np
import pandas as pd
import streamlit as st
from src.components.dashboard import _data, _model_results
from src.analysis.scoring import calculate_laptop_scores

ASSETS = Path(__file__).resolve().parents[2] / 'assets'
SORTS = {'Nilai relatif tertinggi': ('relative_value_score', False), 'Harga terendah': ('price', True), 'Spesifikasi tertinggi': ('specification_score', False)}
SEGMENTS = ["Semua kategori", "Standard Budget", "Standard Premium", "Performance Budget", "Performance Premium"]


def esc(x): return html.escape(str(x), quote=True)
def fmt(x, n=0):
    return '—' if pd.isna(x) else f'{float(x):,.{n}f}'.replace(',','_').replace('.',',').replace('_','.')
def money(x): return '—' if pd.isna(x) else 'Rp'+fmt(x/1e6,2)+' jt'
def score(x): return ('+' if pd.notna(x) and x>0 else '')+fmt(x,2)
def svg_img(body, viewbox, cls, alt=''):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" font-family="Arial,sans-serif" font-size="12" fill="#526583">{body}</svg>'
    return f'<img class="{cls}" src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}" alt="{esc(alt)}"/>'
def icon(name):
    paths={'laptop':'<rect x="4" y="4" width="16" height="12" rx="2"/><path d="m4 17-2 4h20l-2-4"/>','tag':'<path d="M3 3h8l10 10-8 8L3 11V3Z"/><circle cx="8" cy="8" r="1"/>','star':'<path d="m12 2 3 7 8 1-6 5 2 8-7-4-7 4 2-8-6-5 8-1z"/>','bulb':'<path d="M9 18h6m-5 4h4M8 15a7 7 0 1 1 8 0l-1 3H9z"/>'}
    return svg_img(f'<g fill="none" stroke="{"#FFE096" if name=="bulb" else "#1951FC"}" stroke-width="1.8" stroke-linejoin="round">{paths[name]}</g>','0 0 24 24','lf-icon')
def art(i):
    color=['#1951FC','#3781FC','#8260D8'][i%3]
    return svg_img(f'<defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="#03195B"/><stop offset="1" stop-color="{color}"/></linearGradient></defs><rect x="32" y="4" width="116" height="66" rx="4" fill="#172944"/><rect x="36" y="8" width="108" height="58" rx="2" fill="url(#g)"/><path d="M36 60Q85 15 144 44V66H36" fill="#78B9F9" opacity=".45"/><path d="M32 70H148L175 80H5Z" fill="#879AB9"/><path d="M76 74H104L109 77H71Z" fill="#DCE7F5"/>','0 0 180 82','lf-art','Ilustrasi laptop generik')

@st.cache_data(show_spinner=False)
def scored_data(df):
    df=df.reset_index(drop=True).copy()
    for col in ['price','ram_gb','penyimpanan_internal_gb','hasil_passmark']:
        df[col]=pd.to_numeric(df[col],errors='coerce')
    return calculate_laptop_scores(df)


def filter_data(df, query='', brand='Semua brand', budget=0, ram=0, storage=0, sort='Nilai relatif tertinggi', segment='Semua kategori'):
    mask=df.price.notna() & (df.price>0)
    if segment != "Semua kategori": mask &= df.nama_cluster.eq(segment).fillna(False)
    if query.strip():
        mask &= (df.nama_laptop.astype('string').str.contains(query.strip(),case=False,regex=False,na=False) | df.brand.astype('string').str.contains(query.strip(),case=False,regex=False,na=False))
    if brand!='Semua brand': mask &= df.brand.eq(brand).fillna(False)
    if budget>0: mask &= df.price.le(budget*1e6)
    if ram>0: mask &= df.ram_gb.ge(ram).fillna(False)
    if storage>0: mask &= df.penyimpanan_internal_gb.ge(storage).fillna(False)
    col,asc=SORTS[sort]
    return df.loc[mask].sort_values(col,ascending=asc,na_position='last',kind='stable')


def best_value(df):
    valid=df.dropna(subset=['relative_value_score'])
    return None if valid.empty else valid.loc[valid.relative_value_score.idxmax()]


def scatter(df, top):
    v=df.dropna(subset=['price','specification_score'])
    if v.empty: return '<div class="lf-empty-chart">Tidak ada laptop dengan skor spesifikasi tersedia.</div>'
    xmax=max(10,math.ceil(float(v.price.max())/1e7)*10)
    x0,y0,w,h=48,12,432,140
    out=[]
    for tick in [0,25,50,75,100]:
        y=y0+h-tick/100*h
        out.append(f'<path d="M{x0} {y}H{x0+w}" stroke="#E5EDF8"/><text x="{x0-7}" y="{y+4}" text-anchor="end">{tick}</text>')
    for t in np.linspace(0,xmax,5):
        x=x0+t/xmax*w
        out.append(f'<text x="{x}" y="{y0+h+16}" text-anchor="middle">{fmt(t,0)}</text>')
    out.append(f'<path d="M{x0} {y0}V{y0+h}H{x0+w}" fill="none" stroke="#A6B9D2"/>')
    for _,r in v.iterrows():
        x=x0+r.price/1e6/xmax*w; y=y0+h-r.specification_score/100*h
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.4" fill="#78B9F9" opacity=".55"/>')
    if top is not None and pd.notna(top.specification_score):
        x=x0+top.price/1e6/xmax*w; y=y0+h-top.specification_score/100*h
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.5" fill="#0B2CB1" stroke="white" stroke-width="1.5"/>')
    out.append('<text x="264" y="187" text-anchor="middle">Harga (Rp juta)</text><text transform="translate(12 82) rotate(-90)" text-anchor="middle">Skor spesifikasi</text>')
    return svg_img(''.join(out),'0 0 500 193','lf-chart','Scatter harga dan skor spesifikasi; titik biru tua menunjukkan nilai relatif tertinggi.')


def header():
    return '<header class="lf-header"><div><div class="lf-crumb">Explore / Laptop Finder</div><h1>Laptop <em>Finder</em></h1><p>Temukan laptop sesuai kategori Modeling, spesifikasi, dan anggaran.</p></div><div class="lf-header-tag">'+icon('laptop')+' Pencarian berbasis data</div></header>'

def kpi(sym,val,label): return f'<div class="lf-kpi"><span>{icon(sym)}</span><div><b>{esc(val)}</b><small>{esc(label)}</small></div></div>'

def results_html(df, sort):
    best=best_value(df)
    price_range='—' if df.empty else money(df.price.min())+' – '+money(df.price.max())
    kpis=kpi('laptop',fmt(len(df)),'Laptop ditemukan')+kpi('tag',price_range,'Rentang harga')+kpi('star',score(best.relative_value_score) if best is not None else '—','Nilai relatif tertinggi')
    cards=[]
    for i,(_,r) in enumerate(df.head(3).iterrows()):
        cards.append(f'<article class="lf-product"><div class="lf-product-top"><span>#{i+1}</span><span>{esc(r.brand)}</span><span class="lf-segment">{esc(r.nama_cluster)}</span></div>{art(i)}<div class="lf-name" title="{esc(r.nama_laptop)}">{esc(r.nama_laptop)}</div><strong class="lf-price">{money(r.price)}</strong><div class="lf-spec">RAM {fmt(r.ram_gb)} GB · Storage {fmt(r.penyimpanan_internal_gb)} GB</div><div class="lf-spec">CPU PassMark {fmt(r.hasil_passmark)}</div><div class="lf-scores"><span>Spesifikasi <b>{fmt(r.specification_score,1)}</b></span><span>Nilai relatif <b>{score(r.relative_value_score)}</b></span></div></article>')
    if not cards: cards=['<div class="lf-empty">Tidak ada laptop yang memenuhi filter. Longgarkan anggaran atau spesifikasi.</div>']
    if best is None:
        insight='<h2>Belum ada rekomendasi nilai relatif.</h2><p>Ubah filter atau periksa spesifikasi mentah. Skor yang tidak tersedia tidak dianggap nol.</p>'
    else:
        insight=f'<h2>{esc(best.nama_laptop)}</h2><div class="lf-insight-value"><b>{score(best.relative_value_score)}</b><span>Relative Value Score<br/>{money(best.price)}</span></div><p>Nilai relatif tertinggi di antara hasil filter, bukan jaminan pilihan terbaik untuk semua kebutuhan.</p>'
    return f'<div class="lf-results"><div class="lf-kpis">{kpis}</div><section class="lf-card"><div class="lf-card-head"><h2>Rekomendasi Laptop</h2><small>{esc(sort)}</small></div><div class="lf-products">{"".join(cards)}</div><div class="lf-caption">Menampilkan {min(3,len(df))} dari {fmt(len(df))} hasil · Ilustrasi generik, bukan foto produk aktual.</div></section><div class="lf-bottom"><section class="lf-card lf-scatter"><h2>Harga vs Skor Spesifikasi</h2>{scatter(df,best)}<div class="lf-caption"><span class="lf-dot"></span> Nilai relatif tertinggi · {fmt(df.specification_score.notna().sum())} laptop berskor</div></section><section class="lf-insight"><div class="lf-insight-tag">{icon("bulb")} Key Insight</div>{insight}<a href="laptop-comparison" target="_self">Bandingkan laptop →</a></section></div></div>'


def render():
    df=scored_data(_model_results(_data())["clustered_data"])
    css=(ASSETS/'finder.css').read_text(encoding='utf-8')
    with st.container(key='finder-page'):
        st.html(f'<style>{css}</style>'+header())
        left,right=st.columns([.29,.71],gap='small')
        with left:
            with st.container(key='finder-filters'):
                st.html('<div class="lf-filter-title">Preferensi Laptop</div>')
                incoming = st.query_params.get("segment")
                if incoming in SEGMENTS and incoming != st.session_state.get("lf_segment_link"):
                    st.session_state["lf_segment"] = incoming
                    # An insight link must show the complete selected segment initially.
                    st.session_state["lf_budget"] = 0.0
                    st.session_state["lf_query"] = ""
                    st.session_state["lf_brand"] = "Semua brand"
                    st.session_state["lf_ram"] = 0
                    st.session_state["lf_storage"] = 0
                    st.session_state["lf_sort"] = "Nilai relatif tertinggi"
                    st.session_state["lf_segment_link"] = incoming
                segment = st.selectbox("Kategori laptop", SEGMENTS, key="lf_segment")
                query=st.text_input('Cari nama laptop',placeholder='Contoh: ThinkPad',key='lf_query')
                budget=st.number_input('Anggaran maksimum (Rp juta)',min_value=0.0,step=1.0,key='lf_budget',help='0 berarti tanpa batas anggaran.')
                brand=st.selectbox('Brand',['Semua brand']+sorted(df.brand.dropna().astype(str).unique().tolist()),key='lf_brand')
                c1,c2=st.columns(2,gap='small')
                with c1:
                    ram=st.selectbox('RAM min. (GB)',[0,4,8,16,32,64,128],format_func=lambda v:'Semua' if v==0 else str(v),key='lf_ram')
                with c2:
                    storage=st.selectbox('Storage min. (GB)',[0,128,256,512,1024,2048,4096],format_func=lambda v:'Semua' if v==0 else str(v),key='lf_storage')
                sort=st.selectbox('Urutkan berdasarkan',list(SORTS),key='lf_sort')
                st.html('<p class="lf-filter-note">Kategori berasal dari Modeling seluruh dataset. Budget = harga di bawah median; Premium = median atau lebih. Filter berlaku otomatis.</p>')
                filtered=filter_data(df,query,brand,budget,ram,storage,sort,segment)
                with st.popover('Lihat seluruh hasil & metode',use_container_width=True):
                    st.caption('Skor dihitung terhadap seluruh dataset, sebelum filter. Relative Value Score = Specification Score − persentil harga (−100 hingga +100). GPU Proxy bukan benchmark. Skor kosong tidak diranking sebagai nol.')
                    cols=['nama_laptop','brand','nama_cluster','price','ram_gb','penyimpanan_internal_gb','specification_score','relative_value_score']
                    st.dataframe(filtered[cols],hide_index=True,height=280,use_container_width=True)
                    st.download_button('Unduh hasil CSV',filtered[cols].to_csv(index=False).encode('utf-8-sig'),'laptopscope_finder.csv','text/csv',key='lf_download')
        with right:
            st.html(results_html(filtered,sort))
