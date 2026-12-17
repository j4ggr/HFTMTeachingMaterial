import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import daspi as dsp
    import numpy as np
    import pandas as pd
    from matplotlib.patches import FancyArrowPatch
    from BigDataAnalytics.config import COLOR, PNG
    import matplotlib.pyplot as plt
    from scipy.stats import binom

    return COLOR, FancyArrowPatch, PNG, binom, dsp, np, pd, plt


@app.cell
def _(dsp):
    lang = 'en'
    dsp.CONFIG.configure(
        language=lang,
        style='daspi')
    labels = {
        'en': {
            # Normal Distribution
            'p1': '1 Wide',
            'p2': '2 Narrow',
            'target': 'Measured variable',
            'rows': ('Density Function', 'Cumulative Distribution Function'),
            'legend_title': 'Process',
            # Binomial Distribution
            'title': 'Binomial Distribution',
            'xlabel': 'Number of Events',
            'ylabel_pdf': 'Probability P(x=k)',
            'ylabel_cdf': 'Cumulative Probability P(x≤k)',
            'legend': 'p={p}, n={n}'
        },
        'fr': {
            # Normal Distribution
            'p1': '1 Large',
            'p2': '2 Étroit',
            'target': 'Variable Mesurée',
            'rows': ('Fonction de densité', 'Fonction de répartition cumulative'),
            'legend_title': 'Process',
            # Binomial Distribution
            'title': 'Distribution Binomiale',
            'xlabel': 'Nombre d\'événements',
            'ylabel_pdf': 'Probabilité P(x=k)',
            'ylabel_cdf': 'Probabilité cumulative P(x≤k)',
            'legend': 'p={p}, n={n}'
        },
        'de': {
            # Normal Distribution
            'p1': '1 Breit',
            'p2': '2 Schmal',
            'target': 'Gemessene Variable',
            'rows': ('Dichtefunktion', 'Kumulative Verteilungsfunktion'),
            'legend_title': 'Prozess',
            # Binomial Distribution
            'title': 'Binomialverteilung',
            'xlabel': 'Anzahl der Ereignisse',
            'ylabel_pdf': 'Wahrscheinlichkeit P(x=k)',
            'ylabel_cdf': 'Kumulative Wahrscheinlichkeit P(x≤k)',
            'legend': 'p={p}, n={n}'
        }
    }
    return labels, lang


@app.cell
def _(FancyArrowPatch, PNG, dsp, labels, lang, np, pd):
    np.random.seed(3)

    _group_name = labels[lang]['legend_title']
    _n = 50
    _df = pd.DataFrame({
        'y': np.concatenate([np.linspace(-1, 1, _n), np.linspace(-2, 2, _n)]),
        _group_name: [labels[lang]['p2']] * _n + [labels[lang]['p1']] * _n})
    _chart = dsp.JointChart(
            source=_df,
            target='y',
            feature=(_group_name, ''),
            hue=_group_name,
            nrows=2,
            ncols=1,
            sharex=True,
            categorical_feature=(True, False),
            target_on_y=False,
            figsize=(5, 5)
        ).plot(
            dsp.FittedDensity,
            strategy='fit',
            possible_dists=('norm',),
            cumulative=False,
            visible_spines='target',
            hide_axis='feature'
        ).plot(
            dsp.FittedDensity,
            strategy='fit',
            possible_dists=('norm',),
            cumulative=True,
            agreements=(2, 4, 6, 8),
            kw_call={'kw_line': {'lw': 1.5}},
        ).stripes(
            spec_limits=dsp.SpecLimits(upper=1),
        ).label(
            axes_titles=labels[lang]['rows'])

    # Add confidence interval arrows for each group
    for _agreement, _y_pos, _pc in zip((2, 4, 6), (0.45, 0.13, 0.0), (68.27, 95.45, 99.73)):
        estim = dsp.LocationDispersionEstimator(
            samples=_df[_df[_group_name] == labels[lang]['p1']]['y'],
            agreement=_agreement,
            strategy='norm')
        arrow = FancyArrowPatch(
            posA=(estim.lcl, _y_pos),
            posB=(estim.ucl, _y_pos),
            arrowstyle='<->',
            color=_chart.plots[0].color,
            mutation_scale=10)
        _text = _chart.axes[0].text(
            x=(estim.lcl + estim.ucl) / 2,
            y=_y_pos,
            s=f'{_pc}%',
            ha='center',
            va='bottom')
        _chart.axes[0].add_patch(arrow)

    for _agreement, _y_pos, _pc in zip((2, 4, 6), (1.45, 1.13, 1.0), (68.27, 95.45, 99.73)):
        estim = dsp.LocationDispersionEstimator(
            samples=_df[_df[_group_name] == labels[lang]['p2']]['y'],
            agreement=_agreement,
            strategy='norm')
        arrow = FancyArrowPatch(
            posA=(estim.lcl, _y_pos),
            posB=(estim.ucl, _y_pos),
            arrowstyle='<->',
            color=_chart.plots[1].color,
            mutation_scale=10)
        _text = _chart.axes[0].text(
            x=(estim.lcl + estim.ucl) / 2,
            y=_y_pos,
            s=f'{_pc}%',
            ha='center',
            va='bottom')
        _chart.axes[0].add_patch(arrow)

    _chart.axes[0].set(ylim=(-0.1, 1.9), xticklabels=[])
    _chart.axes[1].set(ylim=(-0.1, 1.1))
    _chart.save(
        f'Charts/05_wahrscheinlichkeit_normal_{lang}.png', **PNG.KW_SAVEFIG)
    _chart
    return


@app.cell
def _(COLOR, PNG, binom, labels, lang, np, plt):
    _n = 10       # number of trials
    _p = 0.03      # probability of success
    _kw_marker = {'alpha': 0.66, 'marker': '_', 'markersize': 8, 'markeredgewidth': 2}
    _kw_stem = {'alpha': 0.5}
    _kw_scatter = {'marker': _kw_marker['marker'], 's': 64, 'alpha': _kw_marker['alpha']}
    _x = np.arange(0, 45)

    _fig, (_ax_t, _ax_b) = plt.subplots(
        2, 1, sharex=True, figsize=(4, 4))

    # Compute the binomial probability mass function (PMF)
    _pmf = binom.pmf(_x, _n, _p)
    _markerline, _stemlines, _baseline = _ax_t.stem(
        _x, _pmf, 
        markerfmt=COLOR.PRIMARY,
        linefmt=COLOR.HELPER,
        basefmt='none',
        label='pmf: ' + labels[lang]['legend'].format(n=_n, p=_p))
    _markerline.set(**_kw_marker)
    _stemlines.set(**_kw_stem)

    _cdf = binom.cdf(_x, _n, _p)
    _ax_b.scatter(
        _x, _cdf,
        color=COLOR.PRIMARY,
        label='cdf: ' + labels[lang]['legend'].format(n=_n, p=_p),
        **_kw_scatter)

    _n = 100
    # Compute the binomial probability mass function (PMF)
    _pmf = binom.pmf(_x, _n, _p)
    _markerline, _stemlines, _baseline = _ax_t.stem(
        _x, _pmf, 
        markerfmt=COLOR.RED_GOLD,
        linefmt=COLOR.HELPER,
        basefmt='none',
        label='pmf: ' + labels[lang]['legend'].format(n=_n, p=_p))
    # markerline.set_markerfacecolor('none')
    _markerline.set(**_kw_marker)
    _stemlines.set(**_kw_stem)

    _cdf = binom.cdf(_x, _n, _p)
    _ax_b.scatter(
        _x, _cdf,
        color=COLOR.RED_GOLD,
        label='cdf: ' + labels[lang]['legend'].format(n=_n, p=_p),
        **_kw_scatter)

    _n = 1000
    # Compute the binomial probability mass function (PMF)
    _pmf = binom.pmf(_x, _n, _p)
    _markerline, _stemlines, _baseline = _ax_t.stem(
        _x, _pmf, 
        markerfmt=COLOR.TURQUOISE_BLUE,
        linefmt=COLOR.HELPER,
        basefmt='none',
        label='pmf: ' + labels[lang]['legend'].format(n=_n, p=_p))
    # markerline.set_markerfacecolor('none')
    _markerline.set(**_kw_marker)
    _stemlines.set(**_kw_stem)

    _cdf = binom.cdf(_x, _n, _p)
    _ax_b.scatter(
        _x, _cdf,
        color=COLOR.TURQUOISE_BLUE,
        label='cdf: ' + labels[lang]['legend'].format(n=_n, p=_p),
        **_kw_scatter)

    # Add title and labels
    _ax_t.set(
        xlim=(_x[0]-0.5, _x[-1]+0.5),
        title=labels[lang]['ylabel_pdf'])

    _ax_b.set(
        xlabel=labels[lang]['xlabel'],
        title=labels[lang]['ylabel_cdf'])

    for _ax in (_ax_t, _ax_b):
        _ax.grid(True, alpha=0.25)
        _ax.spines['top'].set_visible(False)
        _ax.spines['right'].set_visible(False)

    _fig.legend(
        frameon=True, facecolor='white', framealpha=0.8, edgecolor='#DDDDDD',
        bbox_to_anchor=(1., 0.5), loc='center left')
    _fig.tight_layout()
    _fig.savefig(
        f'Charts/05_wahrscheinlichkeit_binomial_{lang}.png', **PNG.KW_SAVEFIG)
    # Show the plot
    _fig
    return


if __name__ == "__main__":
    app.run()
