# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "marimo>=0.25.2",
# ]
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import daspi as dsp
    import numpy as np
    import pandas as pd
    from BigDataAnalytics.config import PNG, COLOR

    return COLOR, PNG, dsp, np, pd


@app.cell
def _(dsp):
    lang='en'
    dsp.CONFIG.configure(language=lang)
    labels = {
        'en': {
            'figure_of_merit': 'Figure of Merit',
            'productivity': 'Productivity',
            'quality': 'Quality',
            'pareto_optimum': 'Pareto Optimum',
            'variable': 'Variable',
            'month': 'Month',
            'energy_consumption': 'Energy Consumption',
            'hours': 'Operating Hours',
            'failure': 'Failure Rate',
            'reject_rate': 'Reject Rate'
        },
        'fr': {
            'figure_of_merit': 'Indicateur de performance',
            'productivity': 'Productivité',
            'quality': 'Qualité',
            'pareto_optimum': 'Optimum de Pareto',
            'variable': 'Variable',
            'month': 'Mois',
            'energy_consumption': 'Consommation d\'énergie',
            'hours': 'Heures de fonctionnement',
            'failure': 'Taux de défaillance',
            'reject_rate': 'Taux de rejet'
        },
        'de': {
            'figure_of_merit': 'Gütekennzahl',
            'productivity': 'Produktivität',
            'quality': 'Qualität',
            'pareto_optimum': 'Pareto-Optimum',
            'variable': 'Variable',
            'month': 'Monat',
            'energy_consumption': 'Energieverbrauch',
            'hours': 'Betriebsstunden',
            'failure': 'Ausfallrate',
            'reject_rate': 'Ausschussquote'
        }
    }
    return labels, lang


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Pareto Optimization
    """)
    return


@app.cell
def _(COLOR, PNG, dsp, labels, lang, pd):
    _labels = labels[lang]
    df = pd.DataFrame({
        _labels['pareto_optimum']: [True, True, True, False],
        _labels['productivity']: [70, 80, 90, 70],
        _labels['quality']: [90, 85, 70, 80]})

    _chart = dsp.SingleChart(
            source=df,
            target=_labels['productivity'],
            feature=_labels['quality'],
            hue=_labels['pareto_optimum'],
            colors=('black', COLOR.PRIMARY),
            figsize=(4, 4)
        ).plot(
            dsp.Scatter,
            marker='o',
            size=50
        ).plot(
            dsp.Line,
        ).set(
            target_lim=(50, 100),
            feature_lim=(50, 100),
        ).label(
            target_label=True,
            feature_label=True,
        ).save(
            f'Charts/07_optimierung_pareto_{lang}.png', **PNG.KW_SAVEFIG
        )
    _chart
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Figure of Merit
    """)
    return


@app.cell
def _(COLOR, PNG, dsp, labels, lang, np, pd):
    n = 15
    _g1= '1. input'
    _g2= '2. input'
    df2 = pd.DataFrame({
        _g1: np.linspace(10, 150, n),
        _g2: np.linspace(90, 20, n),
        't': list(range(1, n+1))})

    _fom = labels[lang]['figure_of_merit']
    _var = labels[lang]['variable'] 
    df2[_fom] = df2[_g1] * df2[_g2]/30
    df2 = df2.melt(
        id_vars='t',
        value_vars=[_g1, _g2, _fom],
        var_name=_var, 
        value_name='value')
    _chart = dsp.SingleChart(
            source=df2,
            target='value',
            feature='t',
            hue=_var,
            colors=('darkgray', 'dimgray', COLOR.PRIMARY),
            figsize=(4, 4)
        ).plot(
            dsp.Line,
            kw_call={'linewidth': 1},
            visible_spines='feature',
            hide_axis='target'
        ).label(
        ).save(
            f'Charts/07_optimierung_figure-of-merit_{lang}.png', **PNG.KW_SAVEFIG
        )
    _chart
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Prediction
    """)
    return


@app.cell
def _(COLOR, PNG, dsp, labels, lang, np, pd):
    np.random.seed(1)

    _x = np.linspace(30, 36, 240)

    _y_true = (
        100
        + 0.03*(_x-30)
        + 0.28*(_x-32)**2
    )

    _noise = np.random.normal(0, 0.9, len(_x))

    _y = _y_true + _noise

    _df = pd.DataFrame({
        labels[lang]['hours']: _x,
        labels[lang]['energy_consumption']: _y})

    _chart = dsp.SingleChart(
            source=_df,
            target=labels[lang]['energy_consumption'],
            feature=labels[lang]['hours']
        ).plot(
            dsp.Scatter
        ).plot(
            dsp.LoessLine,
            show_fit_ci=True,
            fraction=0.15,
            confidence_level=0.98,
            color=COLOR.PRIMARY
        ).set(
            feature_lim=(29.7, 36.3)
        ).label(
            target_label=True,
            feature_label=True,
        ).save(
            f'Charts/07_optimierung_prognose_{lang}.png', **PNG.KW_SAVEFIG
        )
    _chart
    return


if __name__ == "__main__":
    app.run()
