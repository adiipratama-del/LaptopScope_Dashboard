"""Regression checks using the actual project dataset. Run from the project root."""
from pathlib import Path
import sys
import base64
import re
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.data.preprocessing import prepare_laptop_data
from src.analysis.modeling import run_clustering
from app_pages.analytical_journey import project_overview as ov, eda, modeling as mo, key_insights as ki
from app_pages.interactive_tools import laptop_comparison as cp, laptop_finder as lf


def main():
    raw=pd.read_excel(ROOT/'data/raw/Harga_Laptop_dan_Spesifikasi_Versus.xlsx')
    df=prepare_laptop_data(raw)
    result=run_clustering(df,n_clusters=2)
    scores=lf.scored_data(df)
    # Baseline expectations for the supplied version of the dataset.
    assert raw.shape==(1249,105)
    assert len(df)==1249 and scores.relative_value_score.notna().sum()==1200
    assert len(result['clustered_data'])==1249 and result['selected_k']==2
    assert abs(result['silhouette']-0.451197287)<0.0005
    a=scores.loc[scores.relative_value_score.idxmax()]
    b=scores.loc[scores.relative_value_score.idxmin()]
    assert 'A unggul' in cp.verdict(a,b)[0]
    assert 'B unggul' in cp.verdict(b,a)[0]
    assert cp.verdict(a,a)[0]=='Nilai relatif setara'
    assert 'Belum' in cp.verdict(a,scores[scores.relative_value_score.isna()].iloc[0])[0]
    sample=lf.filter_data(scores,query='Asus Vivobook',budget=30,ram=16,storage=512)
    assert len(sample)==11
    assert sample.price.le(30e6).all() and sample.ram_gb.ge(16).all() and sample.penyimpanan_internal_gb.ge(512).all()
    for sort in lf.SORTS:
        matches=lf.filter_data(scores,budget=30,sort=sort)
        assert lf.best_value(matches).relative_value_score==scores[scores.price<=30e6].relative_value_score.max()
    assert lf.filter_data(scores,query='[unlikely').empty
    assert lf.best_value(scores[scores.relative_value_score.isna()]) is None
    assert 'Tidak ada laptop' in lf.results_html(scores.iloc[:0],next(iter(lf.SORTS)))
    pages={
        'overview':ov._overview_html(df,raw.shape[1]),
        'eda':eda._eda_html(raw,df),
        'modeling':mo._modeling_html(result),
        'comparison':cp.header()+cp.comparison_html(a,b),
        'finder':lf.header()+lf.results_html(sample,next(iter(lf.SORTS))),
        'insights':ki.insights_html(df,result,scores),
    }
    for name,body in pages.items():
        assert len(body)>500
        for encoded in re.findall(r'src="data:[^,]+,([^"\s]+)"',body):
            base64.b64decode(encoded,validate=True)
        print(f'{name}: HTML generated')
    print('PASS: baseline dataset, clustering, scoring, verdict, filters, six HTML pages.')
    print('Native Streamlit widgets and scrolling must still be tested in browser.')

if __name__=='__main__':
    main()
