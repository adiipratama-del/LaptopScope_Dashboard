"""Page 06 — synthesis of actual LAPTOPSCOPE analyses."""
from pathlib import Path
import html
import base64
import pandas as pd
import streamlit as st
from src.components.dashboard import _data, _model_results
from src.analysis.scoring import calculate_laptop_scores

ASSETS = Path(__file__).resolve().parents[2] / 'assets'
FEATURES = {'price':'Harga','hasil_passmark_tunggal':'CPU single','hasil_passmark':'CPU multi','turbo_gpu_mhz':'GPU MHz','ram_gb':'RAM','penyimpanan_internal_gb':'Storage','berat_g':'Berat','ukuran_layar_inch':'Layar'}
COLORS = {'Standard Budget':'#78B9F9','Standard Premium':'#3781FC','Performance Budget':'#8260D8','Performance Premium':'#0B2CB1'}

def e(v): return html.escape(str(v), quote=True)
def fmt(v,d=0): return '—' if pd.isna(v) else f'{v:,.{d}f}'.replace(',','_').replace('.',',').replace('_','.')
def money(v): return 'Rp'+fmt(v/1e6,2)+' jt' if pd.notna(v) else '—'
def signed(v): return ('+' if v>0 else '')+fmt(v,2)
def link(path,label): return f'<a class="ki-link" href="{path}" target="_self">{e(label)} →</a>'
def card(title,tag,body,footer=''): return f'<article class="ki-card"><div class="ki-head"><h2>{e(title)}</h2><span>{e(tag)}</span></div>{body}{footer}</article>'
def bar(label,value,maxval,color,display):
    return f'<div class="ki-bar-row"><span>{e(label)}</span><div class="ki-track"><i style="width:{max(0,min(100,100*value/maxval)):.2f}%;background:{color}"></i></div><b>{e(display)}</b></div>'

def kpi(symbol, value, label):
    paths = {'laptop':'<rect x="4" y="4" width="16" height="12" rx="2"/><path d="m4 17-2 4h20l-2-4"/>', 'segment':'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>', 'check':'<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>'}
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g fill="none" stroke="#1951FC" stroke-width="1.8" stroke-linejoin="round">{paths[symbol]}</g></svg>'
    uri = base64.b64encode(svg.encode()).decode()
    return f'<div><span class="ki-summary-icon"><img alt="" src="data:image/svg+xml;base64,{uri}"/></span><div><b>{e(value)}</b><small>{e(label)}</small></div></div>'

@st.cache_data(show_spinner=False)
def _scores(df): return calculate_laptop_scores(df)

def insights_html(df,results,scored):
    valid=df.copy(); valid['price']=pd.to_numeric(valid.price,errors='coerce')
    valid=valid[valid.price.gt(0)&valid.brand.notna()]
    if valid.empty: return '<p>Data harga dan brand belum tersedia.</p>'
    median=valid.price.median(); under=(valid.price<40e6).mean()*100
    brands=valid.brand.value_counts(); top=brands.index[0]
    corr=valid[list(FEATURES)].apply(pd.to_numeric,errors='coerce').corr()['price'].drop('price').dropna().sort_values(key=lambda x:x.abs(),ascending=False)
    strongest=FEATURES[corr.index[0]] if len(corr) else '—'; r=corr.iloc[0] if len(corr) else float('nan')
    clustered=results['clustered_data']; counts=clustered.nama_cluster.value_counts(); total=int(counts.sum()); largest=counts.idxmax(); k=int(results['selected_k']); silhouette=results['silhouette']
    eligible=scored[scored.relative_value_score.notna() & pd.to_numeric(scored.price,errors='coerce').gt(0)].sort_values('relative_value_score',ascending=False,kind='stable')
    nscore=int(scored.relative_value_score.notna().sum())
    market=f'<div class="ki-big">{money(median)}<small>Median harga laptop</small></div><div class="ki-bars">{bar("< Rp40 jt",under,100,"#1951FC",fmt(under,1)+"%")}{bar(str(top),int(brands.iloc[0]),len(valid),"#78B9F9",fmt(brands.iloc[0])+" unit")}</div><p>{e(top)} paling banyak terwakili dalam dataset, bukan pangsa penjualan.</p>'
    correlations=''.join(bar(FEATURES[x],abs(v),1,'#8260D8' if v<0 else '#3781FC',fmt(v,2)) for x,v in corr.head(4).items())
    specs=f'<div class="ki-big">r = {fmt(r,2)}<small>{e(strongest)} dan harga · Pearson</small></div><div class="ki-bars">{correlations}</div><p>Batang menunjukkan |r|; tanda pada angka menunjukkan arah.</p>'
    segments=''.join(bar(n,int(v),total,COLORS.get(n,'#3781FC'),fmt(v/total*100,1)+'%') for n,v in counts.items())
    model=f'<div class="ki-big">{k} cluster · {len(counts)} segmen<small>Silhouette {fmt(silhouette,3)}</small></div><div class="ki-bars">{segments}</div><p>{e(largest)} adalah segmen terbesar. Harga digunakan setelah clustering.</p>'
    products=''.join(f'<div class="ki-product"><span class="ki-rank">{i}</span><div><b title="{e(row.nama_laptop)}">{e(row.nama_laptop)}</b><small>{money(row.price)} · RAM {fmt(row.ram_gb)} GB</small></div><strong>{signed(row.relative_value_score)}</strong></div>' for i,(_,row) in enumerate(eligible.head(3).iterrows(),1)) or '<p>Belum ada skor nilai relatif yang tersedia.</p>'
    value=f'<div class="ki-products">{products}</div><p>Skor relatif terhadap seluruh dataset (−100 hingga +100). Harga belum diverifikasi secara langsung.</p>'
    rec='''<div class="ki-recs"><div><i>01</i><span><b>Tentukan anggaran</b><small>Gunakan rentang harga dan kebutuhan minimum sebagai filter awal.</small></span></div><div><i>02</i><span><b>Bandingkan spesifikasi</b><small>Periksa CPU, RAM, storage, dan GPU sesuai penggunaan.</small></span></div><div><i>03</i><span><b>Evaluasi nilai relatif</b><small>Gunakan skor sebagai alat bantu, lalu cek harga dan spesifikasi aktual.</small></span></div></div>'''
    best=eligible.iloc[0] if len(eligible) else None
    hero=f'<div class="ki-feature-tag">✦ Kesimpulan utama</div><h2>Pilih sesuai kebutuhan, bukan harga saja.</h2><div class="ki-feature-stat"><strong>{fmt(nscore)}</strong><span>laptop dengan skor lengkap<br/>dari {fmt(len(scored))} observasi</span></div><p>Korelasi bukan kausalitas. GPU Proxy bukan benchmark; ambang PassMark 5.000 masih sementara. Data Versus bukan inventaris pasar real-time.</p><div class="ki-actions">{link("laptop-finder","Temukan laptop")}{link("laptop-comparison","Bandingkan")}</div>'
    return f'''<main class="ki-page"><header class="ki-header"><div><div class="ki-crumb">Insights / Key Insights &amp; Recommendations</div><h1>Key Insights &amp; <em>Recommendations</em></h1><p>Rangkuman temuan analisis dan panduan memilih laptop berdasarkan data.</p></div><div class="ki-summary">{kpi('laptop',fmt(len(df)),'Laptop')}{kpi('segment',len(counts),'Segmen')}{kpi('check',fmt(nscore),'Skor lengkap')}</div></header><section class="ki-grid">{card('Market Insights','Overview',market,link('./','Gambaran pasar'))}{card('Specification Insights','EDA',specs,link('preprocessing-eda','Eksplorasi EDA'))}{card('Segment Insights','Modeling',model,link('modeling','Lihat segmentasi'))}{card('Best Relative Value','Top 3',value,link('laptop-finder','Eksplorasi nilai relatif'))}{card('Recommendations','Panduan',rec,link('laptop-comparison','Mulai perbandingan'))}<article class="ki-feature">{hero}</article></section></main>'''

def render():
    df=_data()
    st.html('<style>'+ (ASSETS/'insights.css').read_text(encoding='utf-8') +'</style>'+insights_html(df,_model_results(df),_scores(df)))
