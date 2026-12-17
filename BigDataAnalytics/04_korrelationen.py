import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    from io import StringIO

    import daspi as dsp
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    from BigDataAnalytics.config import COLOR, PNG


    return COLOR, Line2D, PNG, Patch, StringIO, dsp, pd, plt


@app.cell
def _(StringIO, dsp, pd):
    lang = 'en'
    dsp.CONFIG.configure(language=lang)
    labels = {
        'en': {
            'rpm': 'RPM',
            'dB': 'Noise level (dB)',
            'run': 'Run',
            'operator': 'Operator',
            'feed': 'Feed',
            'rpm2': 'RPM',
            'power': 'Power',
            'vibration': 'Vibration',
            'ambient_pressure': 'Ambient pressure',
            'roughness': 'Roughness',
            'part_temp': 'Part temperature',
            'humidity': 'Humidity',
            'tool_condition': 'Tool condition',
            'scrap': 'Scrap',
            'meas': 'Measured value',
            'predicted': 'Predicted',
            'residual': 'Residual',
            'fit': 'Fit',
            'points': 'Points',
            'lines': 'Lines',
        },
        'fr': {
            'rpm': 'Régime (rpm)',
            'dB': 'Niveau de bruit (dB)',
            'run': 'Passage',
            'operator': 'Opérateur',
            'feed': 'Avance',
            'rpm2': 'Régime',
            'power': 'Puissance',
            'vibration': 'Vibration',
            'ambient_pressure': 'Pression ambiante',
            'roughness': 'Rugosité',
            'part_temp': 'Température de la pièce',
            'humidity': 'Humidité',
            'tool_condition': 'État de l’outil',
            'scrap': 'Rebut',
            'meas': 'Valeur mesurée',
            'predicted': 'Prédite',
            'residual': 'Résidu',
            'fit': 'Ajustement',
            'points': 'Points',
            'lines': 'Lignes'
        },
        'de': {
            'rpm': 'Drehzahl (rpm)',
            'dB': 'Geräuschpegel (dB)',
            'run': 'Durchlauf',
            'operator': 'Bediener',
            'feed': 'Vorschub',
            'rpm2': 'Drehzahl',
            'power': 'Leistung',
            'vibration': 'Vibration',
            'ambient_pressure': 'Umgebungsdruck',
            'roughness': 'Rauheit',
            'part_temp': 'Bauteiltemp',
            'humidity': 'Luftfeuchte',
            'tool_condition': 'Werkzeugzustand',
            'scrap': 'Ausschuss',
            'meas': 'Messwerte',
            'predicted': 'Prognose',
            'residual': 'Residuum',
            'fit': 'Anpassung',
            'points': 'Punkte',
            'lines': 'Linien'
        }
        }

    reg_data = f'''{labels[lang]['rpm']},{labels[lang]['dB']}
    500,55.4
    600,61.5
    700,60.8
    800,63.2
    900,65.6
    1000,71.4
    1100,70.5
    1200,76.0
    1300,76.2
    1400,79.6
    1500,80.0
    1600,81.0
    1700,82.1
    1800,84.7
    1900,86.1
    2000,89.2
    2100,89.1
    2200,93.5
    2300,92.3
    2400,95.6
    '''
    df_reg = pd.read_csv(StringIO(reg_data))

    corr_data = f'''{labels[lang]['run']},{labels[lang]['operator']},{labels[lang]['feed']},{labels[lang]['rpm2']},{labels[lang]['power']},{labels[lang]['vibration']},{labels[lang]['ambient_pressure']},{labels[lang]['roughness']},{labels[lang]['part_temp']},{labels[lang]['humidity']},{labels[lang]['tool_condition']},{labels[lang]['scrap']}
    1,3,0.22,2800,5.8,1.8,1007,1.9,42,48,98,3.2
    2,1,0.25,2950,6.1,2,1025,2,44,55,97,3.5
    3,5,0.2,3100,6,1.7,1016,1.8,45,51,96,2.9
    4,2,0.28,3050,6.5,2.3,1045,2.3,43,49,95,4.1
    5,4,0.24,3200,6.7,2.4,1005,2.4,47,60,94,4
    6,6,0.21,3000,6.2,1.9,1037,2,44,47,92,3.3
    7,1,0.3,3300,7.2,2.8,1058,2.8,50,58,91,4.7
    8,5,0.26,3150,6.8,2.5,1017,2.4,46,53,90,4.2
    9,2,0.27,3400,7.5,2.9,1029,2.9,52,62,89,4.8
    10,4,0.23,3250,6.9,2.2,1048,2.2,48,50,88,3.8
    11,6,0.32,3500,8,3.1,1005,3.1,54,45,87,5.5
    12,3,0.29,3450,7.7,2.8,1035,2.8,53,64,86,5
    13,1,0.25,3550,7.6,2.5,1057,2.5,52,57,85,4.4
    14,5,0.33,3600,8.2,3.3,1015,3.2,56,59,84,5.7
    15,2,0.31,3650,8.3,3,1027,3,57,48,83,5.2
    16,4,0.28,3700,8.1,2.7,1050,2.7,58,54,82,4.8
    17,6,0.35,3750,8.6,3.5,1010,3.5,59,61,80,6.3
    18,3,0.27,3800,8.4,2.8,1038,2.8,61,50,79,5
    19,5,0.34,3900,8.9,3.6,1060,3.6,63,56,78,6.5
    20,1,0.3,3850,8.5,3.1,1019,3.1,60,52,77,5.4
    21,2,0.36,4000,9.2,3.8,1026,3.7,65,49,76,6.8
    22,4,0.29,4050,9,3.2,1045,3,67,63,75,5.5
    23,6,0.33,4100,9.1,3.5,1007,3.4,66,58,74,6.2
    24,3,0.37,4200,9.5,4,1040,3.9,69,55,73,7.1
    25,1,0.31,4150,9.2,3.4,1057,3.2,68,46,72,5.7
    26,5,0.38,4300,9.8,4.1,1015,4,71,60,71,7.3
    27,2,0.34,4250,9.4,3.6,1029,3.5,70,53,69,6.3
    28,4,0.39,4400,10,4.2,1046,4.1,73,51,68,7.5
    29,6,0.32,4350,9.6,3.5,1005,3.4,72,65,67,6.1
    30,3,0.4,4500,10.3,4.4,1039,4.3,75,57,66,8
    31,5,0.35,4450,10,3.8,1057,3.8,74,54,65,6.8
    32,1,0.42,4600,10.6,4.6,1017,4.5,77,59,64,8.2
    33,2,0.36,4550,10.1,3.9,1026,3.9,76,50,63,7
    34,4,0.43,4700,10.8,4.7,1046,4.6,79,61,62,8.4
    35,6,0.37,4650,10.4,4,1006,4,80,48,60,7.1
    36,3,0.44,4800,11,4.9,1038,4.8,82,55,59,8.8
    37,1,0.38,4750,10.7,4.2,1056,4.2,83,52,58,7.4
    38,5,0.45,4900,11.2,5,1019,4.9,81,64,57,9
    39,2,0.39,4850,10.8,4.3,1027,4.3,84,47,56,7.6
    40,4,0.46,5000,11.4,5.1,1048,5,86,58,55,9.2
    '''
    df_corr = pd.read_csv(StringIO(corr_data))

    return df_corr, df_reg, labels, lang


@app.cell
def _(COLOR):
    def edge_projection(ax, x, y, z):
        # auf Boden (XY-Ebene)
        ax.plot(
            [x, x],
            [y, y],
            [0, z],
            '--',
            color=COLOR.HELPER,
            alpha=0.5)

        # entlang X
        ax.plot(
            [0, x],
            [y, y],
            [0, 0],
            '--',
            color=COLOR.HELPER,
            alpha=0.5)

        # entlang Y
        ax.plot(
            [x, x],
            [0, y],
            [0, 0],
            '--',
            color=COLOR.HELPER,
            alpha=0.5)

    return (edge_projection,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Vektoren
    """)
    return


@app.cell
def _(COLOR, PNG, edge_projection, lang, plt):
    fig_1 = plt.figure(figsize=(10, 7))
    _ax = fig_1.add_subplot(111, projection='3d')

    _x, _y, _z = 1, 3, 2

    # Vektor
    _ax.quiver(
        0, 0, 0,
        _x, _y, _z,
        color=COLOR.PRIMARY,
        linewidth=3,
        arrow_length_ratio=0.1
    )

    # Endpunkt
    _ax.scatter(
        _x, _y, _z,
        s=250,
        color=COLOR.PRIMARY,
        edgecolors='white',
        linewidth=2
    )

    # Projektionen
    edge_projection(_ax, _x, _y, _z)

    # leichter Schatten auf Boden
    _ax.plot(
        [0, _x],
        [0, _y],
        [0, 0],
        color=COLOR.PRIMARY_LIGHT,
        linewidth=2,
        alpha=0.25
    )

    # Beschriftung
    # _ax.text(_x + 0.1, _y + 0.1, _z, f'({_x}, {_y}, {_z})', fontsize=12)

    # Dezente Optik
    _ax.xaxis.pane.fill = False
    _ax.yaxis.pane.fill = False
    _ax.zaxis.pane.fill = False

    for _axis in [_ax.xaxis, _ax.yaxis, _ax.zaxis]:
        _axis._axinfo['grid']['color'] = (0.85, 0.85, 0.85, 0.4)
        _axis._axinfo['grid']['linewidth'] = 0.6
    _ax.xaxis._axinfo['juggled'] = (1, 0, 2)
    _ax.yaxis._axinfo['juggled'] = (0, 1, 2)
    _ax.zaxis._axinfo['juggled'] = (1, 2, 0)

    _lim = (-0, 3.5)
    _ticks = list(range(0, 4))
    _ax.set(
        xlim=_lim,
        ylim=_lim,
        zlim=_lim,
        xticks=_ticks,
        yticks=_ticks,
        zticks=_ticks,
        xlabel='X',
        ylabel='Y',
        zlabel='Z',)

    _ax.view_init(elev=20, azim=-60)

    fig_1.savefig(
        fname=f'Charts\\04_korrelationen_vektoren-math_{lang}.png',
        **PNG.KW_SAVEFIG)
    fig_1
    return


@app.cell
def _(COLOR, PNG, edge_projection, lang, plt):
    fig_2 = plt.figure(figsize=(10, 8))
    _ax = fig_2.add_subplot(111, projection='3d')
    with open('kunden.csv', 'r', encoding='utf-8') as f:
        _labels = next(f).strip().split(';')
        kunden: list[tuple[int, ...]] = [
            tuple(map(int, line.strip().split(';'))) for line in f]

    for _x, _y, _z in kunden:
        edge_projection(_ax, _x, _y, _z)

    _lim = (0, None)
    _ax.set_xlim(left=0)
    _ax.set_ylim(bottom=0)
    _ax.set_zlim(bottom=0)
    _ax.set_xlabel(_labels[0])
    _ax.set_ylabel(_labels[1])
    _ax.set_zlabel(_labels[2])

    # Dezente Optik
    _ax.xaxis.pane.fill = False
    _ax.yaxis.pane.fill = False
    _ax.zaxis.pane.fill = False

    for _axis in [_ax.xaxis, _ax.yaxis, _ax.zaxis]:
        _axis._axinfo['grid']['color'] = (0.85, 0.85, 0.85, 0.4)
        _axis._axinfo['grid']['linewidth'] = 0.6
    _ax.xaxis._axinfo['juggled'] = (1, 0, 2)
    _ax.yaxis._axinfo['juggled'] = (0, 1, 2)
    _ax.zaxis._axinfo['juggled'] = (1, 2, 0)

    _x = [k[0] for k in kunden]
    _y = [k[1] for k in kunden]
    _z = [k[2] for k in kunden]

    _ax.scatter(
        _x, _y, _z, 
        s=250,
        c=COLOR.PRIMARY,
        edgecolors='white',
        linewidth=1, 
        depthshade=False)
    fig_2.savefig(
        fname=f'Charts\\04_korrelationen_vektoren-daten_{lang}.png',
        **PNG.KW_SAVEFIG)
    fig_2
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Korrelationsmatrix
    """)
    return


@app.cell
def _(PNG, df_corr, dsp, labels, lang, plt):
    correlation_columns = [
        labels[lang]['feed'],
        labels[lang]['rpm2'],
        labels[lang]['power'],
        labels[lang]['vibration'],
        labels[lang]['ambient_pressure'],
        labels[lang]['roughness'],
        labels[lang]['part_temp'],
        labels[lang]['humidity'],
        labels[lang]['tool_condition'],
        labels[lang]['scrap'],
    ]

    _chart = dsp.SingleChart(
            source=df_corr[correlation_columns],
            target=correlation_columns[0],
            stretch_figsize=False,
        ).plot(
            dsp.Heatmap,
            correlation=True,
            method='pearson',
            mask='upper',
            annot=True,
            fmt='.2f',
            cmap='daspi_diverging',
            cbar=True,
            visible_spines='none'
        ).label(
        )
    plt.setp(_chart.axes.ax.get_xticklabels(), rotation=45, ha="left")

    _chart.save(
        f'Charts\\04_korrelationen_matrix-ul_{lang}.png',
        **PNG.KW_SAVEFIG
    )
    _chart
    return (correlation_columns,)


@app.cell
def _(PNG, correlation_columns, df_corr, dsp, lang, plt):
    _chart = dsp.SingleChart(
            source=df_corr[correlation_columns],
            target=correlation_columns[0],
            stretch_figsize=False,
        ).plot(
            dsp.Heatmap,
            correlation=True,
            method='pearson',
            mask='diagonal',
            annot=True,
            fmt='.2f',
            cmap='daspi_diverging',
            cbar=True,
            visible_spines='none'
        ).label(
        )
    plt.setp(_chart.axes.ax.get_xticklabels(), rotation=45, ha="left")

    _chart.save(
        f'Charts\\04_korrelationen_matrix-diagonal_{lang}.png',
        **PNG.KW_SAVEFIG
    )
    _chart
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Regression
    """)
    return


@app.cell
def _(COLOR, Line2D, PNG, Patch, df_reg, dsp, labels, lang):
    _chart = dsp.SingleChart(
            source=df_reg,
            target=labels[lang]['dB'],
            feature=labels[lang]['rpm'],
            figsize=(5, 4),
        ).plot(
            dsp.Scatter
        ).plot(
            dsp.LinearRegressionLine,
            show_scatter=False,
            show_fit_ci=False,
            show_pred_ci=False,
            color=COLOR.PRIMARY
        )

    # Draw vertical lines for residuals
    _chart.axes[0].vlines(
        x=df_reg[labels[lang]['rpm']],
        ymin=df_reg[labels[lang]['dB']],
        ymax=_chart.plots[1].model.predict(),
        color=COLOR.ANNOTATION,
        linestyle='-.',)

    _x_pred = 1950
    _y_pred = _chart.plots[1].model.predict([1, _x_pred])
    _chart.axes[0].hlines(
        y=_y_pred,
        xmin=0,
        xmax=_x_pred,
        color=COLOR.HELPER,
        linestyle='--')
    _chart.axes[0].vlines(
        x=_x_pred,
        ymin=0,
        ymax=_y_pred,
        color=COLOR.HELPER,
        linestyle='--')
    _chart.axes[0].plot(_x_pred, _y_pred, 'd', markersize=5, color=COLOR.TURQUOISE_BLUE)

    _chart.set(
            target_lim=(50, 100),
            feature_lim=(470, 2430)
        ).label(
            target_label=True,
            feature_label=True,
            legend_data={
                labels[lang]['points']: (
                    (Patch(color=dsp.DEFAULT.PLOTTING_COLOR, alpha=0.5), Patch(color=COLOR.TURQUOISE_BLUE, alpha=0.5)),
                    (labels[lang]['meas'], labels[lang]['predicted'])),
                labels[lang]['lines']: (
                    (Line2D([0], [0], color=COLOR.PRIMARY), Line2D([0], [0], color=COLOR.ANNOTATION, linestyle='-.')),
                    (labels[lang]['fit'], labels[lang]['residual']),),},)

    _chart.save(
        f'Charts\\04_korrelationen_regression_{lang}.png',
        **PNG.KW_SAVEFIG
    )

    return


if __name__ == "__main__":
    app.run()
