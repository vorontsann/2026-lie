import pandas as pd
from scipy import stats
import warnings

warnings.filterwarnings('ignore')

DATA_FILES = {
    'verbal': 'results/verbal.csv',
    'non_verbal': 'results/non_verbal.csv',
    'prosodic_verbal': 'results/prosodic_verbal.csv',
    'non_speech_sounds': 'results/non_speech_sounds.csv',
}

META_COLS = {'participant', 'gender', 'story_type', 'load'}

for name, path in DATA_FILES.items():
    df = pd.read_csv(path)
    feature_cols = [c for c in df.columns if c not in META_COLS]
    rows = []

    for feat in feature_cols:
        # Shapiro-Wilk
        sw_pvals = []
        for g in df['gender'].unique():
            for s in df['story_type'].unique():
                sub = df[(df['gender'] == g) & (df['story_type'] == s)][feat].dropna()
                if len(sub) >= 3:
                    _, p = stats.shapiro(sub)
                    sw_pvals.append(p)
        min_sw = min(sw_pvals) if sw_pvals else float('nan')

        # Mann-Whitney U
        m = df[df['gender'] == 'm'][feat].dropna()
        f = df[df['gender'] == 'f'][feat].dropna()
        if len(m) >= 2 and len(f) >= 2:
            mw_u, mw_p = stats.mannwhitneyu(m, f, alternative='two-sided')
        else:
            mw_u, mw_p = float('nan'), float('nan')

        # Kruskal-Wallis
        kw = {}
        for g in ['m', 'f']:
            groups = [df[(df['gender'] == g) & (df['load'] == l)][feat].dropna() for l in [1, 2, 3]]
            valid = [gr for gr in groups if len(gr) >= 2]
            if len(valid) == 3:
                h, p = stats.kruskal(*groups)
                kw[g] = (round(h, 3), round(p, 4))
            else:
                kw[g] = (float('nan'), float('nan'))

        rows.append({
            'Признак': feat,
            'SW min p': round(min_sw, 4),
            'Норм.': 'да' if min_sw > 0.05 else 'нет',
            'MW U': round(mw_u, 1),
            'MW p (гендер)': round(mw_p, 4),
            'Знач. гендер': 'да' if mw_p < 0.05 else 'нет',
            'KW H (муж)': kw['m'][0],
            'KW p (муж)': kw['m'][1],
            'Знач. нагр. муж': 'да' if kw['m'][1] < 0.05 else 'нет',
            'KW H (жен)': kw['f'][0],
            'KW p (жен)': kw['f'][1],
            'Знач. нагр. жен': 'да' if kw['f'][1] < 0.05 else 'нет',
        })

    result = pd.DataFrame(rows)

    print(f"\n{'=' * 80}")
    print(f"  {name.upper()}")
    print(f"{'=' * 80}")
    print(result.to_string(index=False))