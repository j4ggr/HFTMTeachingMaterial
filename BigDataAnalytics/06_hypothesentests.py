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

    return COLOR, FancyArrowPatch, PNG, dsp, np, pd


@app.cell
def _(dsp):
    lang = 'de'
    dsp.CONFIG.configure(language=lang)
    labels = {
        'en': {
            'g1': 'Population',
            'g2': 'Sample',
            'g_name': 'Origin',
            'fig_title': 'Hypothesis Test Sample vs Population',
            'sub_title': 'Are the means and variances of the sample and the population equal?'
        },
        'fr': {
            'g1': 'Population',
            'g2': 'Échantillon',
            'g_name': 'Origine',
            'fig_title': 'Test d\'hypothèse Échantillon vs Population',
            'sub_title': 'Les moyennes et variances de l\'échantillon et de la population sont-elles égales?'
        },
        'de': {
            'g1': 'Grundgesamtheit',
            'g2': 'Stichprobe',
            'g_name': 'Ursprung',
            'fig_title': 'Hypothesentest Stichprobe vs Grundgesamtheit',
            'sub_title': 'Sind Mittelwerte und Streuung der Stichprobe und der Grundgesamtheit gleich?'
        }
    }
    g1 = labels[lang]['g1']
    g2 = labels[lang]['g2']
    g_name = labels[lang]['g_name']
    return g1, g2, g_name, labels, lang


@app.cell
def _(COLOR, FancyArrowPatch, PNG, dsp, g1, g2, g_name, labels, lang, np, pd):
    n = 300
    np.random.seed(3)
    df = pd.DataFrame({
        'value': np.random.randn(n),
        g_name: [g1 if i < n-10 else g2 for i in range(n)]})
    _chart = dsp.SingleChart(
            source=df, 
            target='value', 
            feature=g_name,
            hue=g_name,
            categorical_feature=True,
            target_on_y=False,
            colors=('black', COLOR.PRIMARY),
            figsize=(5, 5)
        ).plot(
            dsp.Scatter,
            kw_call={
                'marker': '|',
                's': 100}
        ).plot(
            dsp.CenterLocation,
            show_center=True,
            show_line=True,
            kw_call={
                'marker': '|',
                'markeredgewidth': 2,
                'markersize': 20}
        ).plot(
            dsp.FittedDensity,
            strategy='fit',
            possible_dists=('norm',),
            cumulative=False,
            visible_spines='target',
            hide_axis='feature',
            fill=True,
            height=0.7,
        ).label(
            fig_title=labels[lang]['fig_title'],
            sub_title=labels[lang]['sub_title']
        )

    _ax = _chart.axes[0]
    _ax.set(
        xlim=(-3.5, 3.4),
        ylim=(-0.3, 2.0),
        xticklabels=[])

    # Annotate the means on the plot
    _dy = - 0.1
    f0, mu = _chart.plots[2].source.loc[0, [g_name, 'value']]
    _ax.text(
        mu, f0 + _dy, r'$\mu$', ha='center', va='top', size=12, color='black')

    f1, x_bar = _chart.plots[3].source.loc[0, [g_name, 'value']]
    _ax.text(
        x_bar, f1 + _dy, r'$\bar{x}$', ha='center', va='top', size=12, color=COLOR.PRIMARY)


    # Annotate the standard deviations on the plot
    _dy = 0.12
    sigma, s = df.groupby(g_name)['value'].std()
    arr = FancyArrowPatch(
        (x_bar, f1 + _dy), (x_bar + s, f1 + _dy),
        arrowstyle='->,head_width=.15', mutation_scale=20, color=COLOR.PRIMARY)
    _ax.add_patch(arr)
    _ax.annotate(
        '$s$', (.5, .5), xycoords=arr, ha='center', va='bottom',
        color=COLOR.PRIMARY, size=12)

    arr = FancyArrowPatch(
        (mu, f0 + _dy), (mu + sigma, f0 + _dy),
        arrowstyle='->,head_width=.15', mutation_scale=20, color='black')
    _ax.add_patch(arr)
    _ax.annotate(
        '$\sigma$', (.5, .5), xycoords=arr, ha='center', va='bottom',
        color='black', size=12)

    _chart.save(
        f'Charts/06_hypothesentest_verteilung_{lang}.png', **PNG.KW_SAVEFIG)
    _chart
    return (sigma,)


@app.cell
def _(sigma):
    sigma
    return


if __name__ == "__main__":
    app.run()
