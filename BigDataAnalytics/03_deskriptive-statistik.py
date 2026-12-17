import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import daspi as dsp
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch, Patch
    from matplotlib.lines import Line2D
    from BigDataAnalytics.config import PNG, COLOR

    return COLOR, FancyArrowPatch, Line2D, PNG, Patch, dsp, np, pd


@app.cell
def _(dsp):
    lang = 'fr'
    dsp.CONFIG.configure(language=lang)
    labels = {
        'en': {
            'Q0': 'Minimum',
            'Q1': '1. Quartil (Q1)',
            'Q2': 'Median',
            'Q3': '3. Quartil (Q3)',
            'Q4': 'Maximum',
            'y_hist': 'Frequency (per bin)',
            'y_rel': 'Relative frequency (per bin)',
            'x_rel': 'Standard normal distribution',
            'x_bar': 'Mean',
            'outlier': 'Outlier',
            'anomaly': 'Anomaly',
            'signal': 'signal',
            'time': 'time (s)',
            'cumulated': 'Cumulated',
            'yes': 'Yes',
            'no': 'No'
        },
        'fr': {
            'Q0': 'Minimum',
            'Q1': '1er quartile (Q1)',
            'Q2': 'Médiane',
            'Q3': '3e quartile (Q3)',
            'Q4': 'Maximum',
            'y_hist': 'Fréquence (par classe)',
            'y_rel': 'Fréquence relative (par classe)',
            'x_rel': 'Distribution normale standard',
            'x_bar': 'Moyenne',
            'outlier': 'Valeur aberrante',
            'anomaly': 'Anomalie',
            'signal': 'signal',
            'time': 'temps (s)',
            'cumulated': 'Cumulée',
            'yes': 'Oui',
            'no': 'Non'
        },
        'de': {
            'Q0': 'Minimum',
            'Q1': '1. Quartil (Q1)',
            'Q2': 'Median',
            'Q3': '3. Quartil (Q3)',
            'Q4': 'Maximum',
            'y_hist': 'Häufigkeit (je Klasse)',
            'y_rel': 'Relative Häufigkeit (je Klasse)',
            'x_rel': 'Standard Normalverteilung',
            'x_bar': 'Mittelwert',
            'outlier': 'Ausreisser',
            'anomaly': 'Anomalie',
            'signal': 'signal',
            'time': 'Zeit (s)',
            'cumulated': 'Kumuliert',
            'yes': 'Ja',
            'no': 'Nein'
        }
    }
    return labels, lang


@app.cell
def _(np, pd):
    np.random.seed(3)
    norm = np.random.normal(20, 5, 250)
    outliers = np.random.normal(35, 2, 30)
    _x = np.concatenate([norm, outliers])

    df_dist = pd.DataFrame({'x': _x, 'position': np.arange(_x.size)})
    return df_dist, outliers


@app.cell
def _(np, pd):
    np.random.seed(3)
    _x = np.linspace(0, 10, 200)
    _trend = np.concatenate([
        np.linspace(4, 4.3, _x.size//2),
        np.linspace(4.3, 4, _x.size//2)])
    _noise = np.random.normal(0, 0.3, _x.shape)
    _y = _trend + _noise
    df_signal = pd.DataFrame({'x': _x, 'y': _y, 'trend': _trend, 'noise': _noise})
    return (df_signal,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Glättung
    """)
    return


@app.cell
def _(COLOR, PNG, df_signal, dsp, labels, lang):
    _chart = dsp.SingleChart(
            source=df_signal,
            target='y',
            feature='x',
            figsize=(5, 4),
        ).plot(
            dsp.Scatter
        ).plot(
            dsp.MovingAverageLine,
            window=20,
            color=COLOR.PRIMARY
        ).plot(
            dsp.MovingAverageLine,
            window=5,
            color=COLOR.TURQUOISE_BLUE
        ).label(
            target_label=labels[lang]['signal'],
            feature_label=labels[lang]['time']
        ).save(
            f'Charts/03_deskriptive-statistik_gleitender_durchschnitt_{lang}.png', **PNG.KW_SAVEFIG
        )
    _chart
    return


@app.cell
def _(COLOR, PNG, df_signal, dsp, labels, lang):
    _chart = dsp.SingleChart(
            source=df_signal,
            target='y',
            feature='x',
            figsize=(5, 4),
        ).plot(
            dsp.Scatter
        ).plot(
            dsp.ExponentialSmoothingLine,
            alpha=0.05,
            color=COLOR.PRIMARY
        ).plot(
            dsp.ExponentialSmoothingLine,
            alpha=0.2,
            color=COLOR.TURQUOISE_BLUE
        ).label(
            target_label=labels[lang]['signal'],
            feature_label=labels[lang]['time']
        ).save(
            f'Charts/03_deskriptive-statistik_exponentielle_glättung_{lang}.png', **PNG.KW_SAVEFIG
        )
    _chart
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Boxplot
    """)
    return


@app.cell
def _(COLOR, FancyArrowPatch, PNG, df_dist, dsp, labels, lang, np, outliers):
    _chart = dsp.SingleChart(
            source=df_dist,
            target='x',
            figsize=(5, 4),
            target_on_y=False
        ).plot(
            dsp.Box,
            fill=True
        ).label(
        )
    _ax = _chart.axes[0]
    _ax.spines['left'].set_visible(False)
    _ax.yaxis.set_visible(False)
    _ax.set(xlim=(0, 45), ylim=(-0.4, 0.7))

    q1, whisker_low = _ax.lines[0].get_xdata()
    q3, whisker_high = _ax.lines[1].get_xdata()
    q2 = df_dist['x'].median()
    y_whisker = _ax.lines[2].get_ydata()[1]
    y_q2 = _ax.lines[4].get_ydata()[1]
    _kw_arrow = {
        'arrowstyle': '->,head_width=.15',
        'mutation_scale': 20,
        'color': COLOR.PRIMARY}
    _kw_annotate = {
        'ha': 'center',
        'va': 'bottom',
        'color': COLOR.PRIMARY,
        'size': 12}

    _arr = FancyArrowPatch((whisker_low + 2, 0.3), (whisker_low, y_whisker), **_kw_arrow)
    _ax.add_patch(_arr)
    _ax.annotate(labels[lang]['Q0'], (1.0, 1.0), xycoords=_arr, **_kw_annotate)

    _arr = FancyArrowPatch((q1 - 1.5, 0.5), (q1, y_q2), **_kw_arrow)
    _ax.add_patch(_arr)
    _ax.annotate(labels[lang]['Q1'], (0.0, 1.0), xycoords=_arr, **_kw_annotate)

    _arr = FancyArrowPatch((q2, 0.6), (q2, y_q2), **_kw_arrow)
    _ax.add_patch(_arr)
    _ax.annotate(labels[lang]['Q2'], (0.5, 1.0), xycoords=_arr, **_kw_annotate)

    _arr = FancyArrowPatch((q3 + 1.5, 0.5), (q3, y_q2), **_kw_arrow)
    _ax.add_patch(_arr)
    _ax.annotate(labels[lang]['Q3'], (1.0, 1.0), xycoords=_arr, **_kw_annotate)

    _arr = FancyArrowPatch((whisker_high - 2, 0.3), (whisker_high, y_whisker), **_kw_arrow)
    _ax.add_patch(_arr)
    _ax.annotate(labels[lang]['Q4'], (0.0, 1.0), xycoords=_arr, **_kw_annotate)

    _kw_annotate['va'] = 'top'
    _arr = FancyArrowPatch((np.quantile(df_dist['x'], 0.85), -0.2), (df_dist['x'].mean(), 0), **_kw_arrow)
    _ax.add_patch(_arr)
    _ax.annotate(labels[lang]['x_bar'], (1.0, 0.0), xycoords=_arr, **_kw_annotate)

    _arr = FancyArrowPatch((np.quantile(outliers, 0.9), -0.25), (outliers.max(), 0), **_kw_arrow)
    _ax.add_patch(_arr)
    _ax.annotate(labels[lang]['outlier'], (0.0, 0.0), xycoords=_arr, **_kw_annotate)

    _chart.save(
        f'Charts/03_deskriptive-statistik_boxplot_{lang}.png', **PNG.KW_SAVEFIG)
    _chart
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Histogramm
    """)
    return


@app.cell
def _(COLOR, PNG, df_dist, dsp, labels, lang, outliers):
    
    anomaly_area = dsp.StripeSpan(
        label=labels[lang]['anomaly'],
        lower_position=outliers.min(),
        upper_position=outliers.max(),
        color=COLOR.PRIMARY,
        orientation='vertical')

    _chart = dsp.SingleChart(
            source=df_dist,
            target='x',
            figsize=(5, 4),
            target_on_y=False,
        ).plot(
            dsp.GaussianKDE,
            fill=False,
            height=78
        ).plot(
            dsp.Hist,
            visible_spines='target'
        ).stripes(
            [anomaly_area],
            mean=True,
        ).label(
            feature_label=labels[lang]['y_hist']
        ).save(
            f'Charts/03_deskriptive-statistik_histogram_{lang}.png', 
            **PNG.KW_SAVEFIG)
    _chart  
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Relative Häufigkeit
    """)
    return


@app.cell
def _(COLOR, Line2D, PNG, Patch, dsp, labels, lang, np, pd):

    np.random.seed(0)
    _n_bins = 15
    _norm = np.random.normal(0, 1, 1_000)
    df_rel = pd.DataFrame({
        labels[lang]['x_rel']: _norm,})

    _chart = dsp.SingleChart(
            source=df_rel,
            target=labels[lang]['x_rel'],
            target_on_y=False,
        ).plot(
            dsp.Hist,
            bins=_n_bins,
            weights=np.ones_like(_norm)/len(_norm),
            histtype='bar',
            cumulative=False,
            color=COLOR.PRIMARY
        ).plot(
            dsp.Hist,
            bins=_n_bins,
            weights=np.ones_like(_norm)/len(_norm),
            histtype='step',
            cumulative=True,
        ).set(
            target_lim=(-3., 2.75),
            feature_lim=(0, 1.02),
        ).label(
            target_label=True,
            feature_label=labels[lang]['y_rel'],
            legend_data={
                labels[lang]['cumulated']: (
                    (Line2D([0], [0], c=dsp.DEFAULT.PLOTTING_COLOR), Patch(color=COLOR.PRIMARY, alpha=0.5)),
                    (labels[lang]['yes'], labels[lang]['no'])),}
        ).save(
            f'Charts/03_deskriptive-statistik_relative_häufigkeit_{lang}.png', 
            **PNG.KW_SAVEFIG)
    _chart
    return


if __name__ == "__main__":
    app.run()
