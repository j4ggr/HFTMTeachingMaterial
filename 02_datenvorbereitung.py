import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import daspi as dsp
    import numpy as np
    import pandas as pd
    from matplotlib.patches import FancyArrowPatch
    from BigDataAnalytics.config import PNG, COLOR

    return COLOR, PNG, dsp, np, pd


@app.cell
def _(dsp):
    lang = 'en'
    dsp.CONFIG.configure(language=lang)
    labels = {
        'en': {
            'axes_titles': ('Target variable', 'Dispersion around the trend'),
            'feature_label': 'Observation series',
            'group_name': 'Preprocessed',
            'group_norm': ('Original', 'Normalized'),
            'group_std': ('Original', 'Standardized'),
            'target_label': 'Target variable',
        },
        'fr': {
            'axes_titles': ('Variable cible', 'Dispersion autour de la tendance'),
            'feature_label': 'Série d\'observations',
            'group_name': 'Prétraité',
            'group_norm': ('Original', 'Normalisée'),
            'group_std': ('Original', 'Standardisée'),
            'target_label': 'Variable cible',
        },
        'de': {
            'axes_titles': ('Zielvariable', 'Streuung um den Trend'),
            'feature_label': 'Beobachtungsreihe',
            'group_name': 'Vorverarbeitet',
            'group_norm': ('Original', 'Normalisiert'),
            'group_std': ('Original', 'Standardisiert'),
            'target_label': 'Zielvariable',
        }
    }
    return labels, lang


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Detrending
    """)
    return


@app.cell
def _(COLOR, PNG, dsp, labels, lang, np, pd):
    np.random.seed(3)
    _x = np.arange(150)+1
    _trend = 20 + 0.0001 * _x
    _noise = np.random.normal(0, 0.015, size=_x.shape)
    _y = _trend + _noise
    _df = pd.DataFrame({'x': _x, 'trend': _trend, 'noise': _noise, 'y': _y})
    _df['detrended'] = np.polyval(
        np.polyfit(_df['x'], _df['y'], 1), 
        _df['x']) - _df['y']
    _chart = dsp.JointChart(
            source=_df, 
            target=('y', 'detrended'), 
            feature='x',
            ncols=1,
            nrows=2,
            sharex=True,
            figsize=(5, 5)
        ).plot(
            dsp.LinearRegressionLine,
            show_scatter=False,
            show_fit_ci=False,
            show_pred_ci=False,
            color=COLOR.PRIMARY
        ).plot(
            dsp.Scatter,
            on_last_axes=True,
        ).plot(
            dsp.LinearRegressionLine,
            show_scatter=False,
            show_fit_ci=False,
            show_pred_ci=False,
            color=COLOR.PRIMARY
        ).plot(
            dsp.Scatter,
            on_last_axes=True,
        ).label(
            axes_titles=labels[lang]['axes_titles'],
            feature_label=labels[lang]['feature_label']
        ).save(
            f'Charts/02_datenvorbereitung_detrend_{lang}.png', **PNG.KW_SAVEFIG
        )
    _chart 
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Standardization
    """)
    return


@app.cell
def _(COLOR, PNG, dsp, labels, lang, np, pd):
    np.random.seed(3)
    _x = np.arange(300)+1
    _y = np.random.normal(6, 0.6, size=_x.shape)
    _y_std = (_y - np.mean(_y)) / np.std(_y)
    _group = (
        [labels[lang]['group_std'][0]] * _x.size 
        + [labels[lang]['group_std'][1]] * _x.size)
    df_std = pd.DataFrame({
        'x': np.concatenate([_x, _x]),
        'y': np.concatenate([_y, _y_std]),
        labels[lang]['group_name']: _group
    })
    _chart = dsp.JointChart(
            source=df_std, 
            target='y', 
            feature='x',
            hue=labels[lang]['group_name'],
            ncols=2,
            nrows=1,
            width_ratios=[2, 1],
            sharey=True,
            colors=(dsp.DEFAULT.PLOTTING_COLOR, COLOR.PRIMARY),
        ).plot(
            dsp.Scatter,
        ).plot(
            dsp.GaussianKDE,
            visible_spines='target',
            hide_axis='feature'
        ).label(
            target_label=labels[lang]['target_label'],
            feature_label=(labels[lang]['feature_label'], ''),
        ).save(
            f'Charts/02_datenvorbereitung_standardisiert_{lang}.png', **PNG.KW_SAVEFIG
        )
    _chart 
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Normalization
    """)
    return


@app.cell
def _(COLOR, PNG, dsp, labels, lang, np, pd):
    np.random.seed(3)
    _x = np.arange(300)+1
    _y = np.random.normal(6, 0.6, size=_x.shape)

    _y_norm = (_y - np.min(_y)) / (np.max(_y) - np.min(_y))
    _group = (
        [labels[lang]['group_norm'][0]] * _x.size 
        + [labels[lang]['group_norm'][1]] * _x.size)
    df_norm = pd.DataFrame({
        'x': np.concatenate([_x, _x]), 
        'y': np.concatenate([_y, _y_norm]),
        labels[lang]['group_name']: _group
    })
    _chart = dsp.JointChart(
            source=df_norm, 
            target='y', 
            feature='x',
            hue=labels[lang]['group_name'],
            ncols=2,
            nrows=1,
            width_ratios=[2, 1],
            sharey=True,
            colors=(COLOR.PRIMARY, dsp.DEFAULT.PLOTTING_COLOR, ),
        ).plot(
            dsp.Scatter,
        ).plot(
            dsp.GaussianKDE,
            visible_spines='target',
            hide_axis='feature'
        ).label(
            target_label=labels[lang]['target_label'],
            feature_label=(labels[lang]['feature_label'], ''),
        ).save(
            f'Charts/02_datenvorbereitung_normalisiert_{lang}.png', **PNG.KW_SAVEFIG
        )
    _chart 
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
