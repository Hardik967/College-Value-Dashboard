import plotly.express as px
import plotly.graph_objects as go


# ---------------------------------------------------
# BAR CHART
# ---------------------------------------------------

def bar_chart(
        df,
        x,
        y,
        title,
        color=None
):

    fig = px.bar(
        df,
        x=x,
        y=y,
        color=color,
        text_auto=True,
        title=title
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    return fig


# ---------------------------------------------------
# LINE CHART
# ---------------------------------------------------

def line_chart(
        df,
        x,
        y,
        title
):

    fig = px.line(
        df,
        x=x,
        y=y,
        markers=True,
        title=title
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    return fig


# ---------------------------------------------------
# PIE CHART
# ---------------------------------------------------

def pie_chart(
        df,
        names,
        values,
        title
):

    fig = px.pie(
        df,
        names=names,
        values=values,
        hole=0.45,
        title=title
    )

    fig.update_layout(
        height=500
    )

    return fig


# ---------------------------------------------------
# DONUT CHART
# ---------------------------------------------------

def donut_chart(
        df,
        names,
        values,
        title
):

    fig = px.pie(
        df,
        names=names,
        values=values,
        hole=0.6,
        title=title
    )

    fig.update_layout(
        height=500
    )

    return fig


# ---------------------------------------------------
# HISTOGRAM
# ---------------------------------------------------

def histogram(
        df,
        column,
        title
):

    fig = px.histogram(
        df,
        x=column,
        nbins=20,
        title=title
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    return fig


# ---------------------------------------------------
# SCATTER
# ---------------------------------------------------

def scatter_chart(
        df,
        x,
        y,
        color,
        title
):

    fig = px.scatter(
        df,
        x=x,
        y=y,
        color=color,
        title=title
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    return fig


# ---------------------------------------------------
# BOX PLOT
# ---------------------------------------------------

def box_plot(
        df,
        x,
        y,
        title
):

    fig = px.box(
        df,
        x=x,
        y=y,
        title=title
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    return fig


# ---------------------------------------------------
# HEATMAP
# ---------------------------------------------------

def heatmap(
        df,
        title
):

    corr = df.corr(numeric_only=True)

    fig = px.imshow(
        corr,
        text_auto=True,
        title=title,
        aspect="auto"
    )

    fig.update_layout(
        height=600
    )

    return fig


# ---------------------------------------------------
# FUNNEL
# ---------------------------------------------------

def funnel_chart(
        labels,
        values,
        title
):

    fig = go.Figure(

        go.Funnel(

            y=labels,

            x=values,

            textinfo="value+percent initial"

        )

    )

    fig.update_layout(
        title=title,
        height=500
    )

    return fig


# ---------------------------------------------------
# GAUGE
# ---------------------------------------------------

def gauge_chart(
        value,
        title
):

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=value,

            title={"text": title},

            gauge={

                "axis": {

                    "range": [0, 100]

                },

                "bar": {

                    "color": "green"

                }

            }

        )

    )

    fig.update_layout(
        height=450
    )

    return fig


# ---------------------------------------------------
# TREEMAP
# ---------------------------------------------------

def treemap(
        df,
        path,
        values,
        title
):

    fig = px.treemap(
        df,
        path=path,
        values=values,
        title=title
    )

    fig.update_layout(
        height=550
    )

    return fig


# ---------------------------------------------------
# AREA CHART
# ---------------------------------------------------

def area_chart(
        df,
        x,
        y,
        title
):

    fig = px.area(
        df,
        x=x,
        y=y,
        title=title
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    return fig