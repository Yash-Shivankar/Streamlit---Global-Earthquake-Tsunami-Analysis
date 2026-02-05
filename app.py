import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =================================================
# APP CONFIGURATION
# =================================================
st.set_page_config(page_title="Global Earthquake & Tsunami Analysis", layout="wide")

# Global matplotlib style (BLACK + TRANSPARENT)
plt.rcParams.update(
    {
        # Figure
        "figure.facecolor": "black",
        "figure.edgecolor": "black",
        # Axes
        "axes.facecolor": "black",
        "axes.edgecolor": "white",
        "axes.labelcolor": "white",
        "axes.titlecolor": "white",
        # Ticks
        "xtick.color": "white",
        "ytick.color": "white",
        # Grid
        "grid.color": "gray",
        "grid.alpha": 0.2,
        # Text
        "text.color": "white",
        # Legend
        "legend.facecolor": "black",
        "legend.edgecolor": "white",
        "legend.labelcolor": "white",
        # Save transparency
        "savefig.facecolor": "black",
        "savefig.edgecolor": "black",
    }
)

# Disable seaborn theme overrides
sns.set_theme(style=None)


# =================================================
# LOAD DATA
# =================================================
@st.cache_data
def load_data():
    return pd.read_csv("earthquake_data_tsunami.csv")


df = load_data()

# =================================================
# SIDEBAR CONTROLS (VISIBLE ON EVERY PAGE)
# =================================================
st.sidebar.title("Global Controls")

# Page Navigation
page = st.sidebar.radio(
    "Page",
    [
        "Overview",
        "Time-Based Trends",
        "Magnitude & Depth",
        "Tsunami Comparison",
        "Geographic Distribution",
        "Correlation Analysis",
        "Insights",
    ],
)

# Event Selector
event_type = st.sidebar.radio(
    "Select Events", ["All Events", "Earthquakes Only", "Tsunamis Only"]
)

# Color Selector
# ================================================
# COLOR CONTROLS (EVENT-SPECIFIC)
# ================================================
st.sidebar.subheader("Event Colors")

eq_color = st.sidebar.color_picker("Earthquake Color", "#00FFAA")

tsunami_color = st.sidebar.color_picker("Tsunami Color", "#FF5555")


def get_event_color(event_value):
    """
    event_value: 0 = earthquake, 1 = tsunami
    """
    return tsunami_color if event_value == 1 else eq_color


# =================================================
# APPLY EVENT FILTER
# =================================================
if event_type == "Earthquakes Only":
    filtered_df = df[df["tsunami"] == 0]
elif event_type == "Tsunamis Only":
    filtered_df = df[df["tsunami"] == 1]
else:
    filtered_df = df.copy()

# =================================================
# OVERVIEW
# =================================================
if page == "Overview":
    st.title("🌍 Earthquake & Tsunami Overview")

    col1, col2, col3 = st.columns(3)
    col1.metric("Records", filtered_df.shape[0])
    col2.metric(
        "Year Range", f"{filtered_df['Year'].min()} – {filtered_df['Year'].max()}"
    )
    col3.metric("Tsunamis", int(filtered_df["tsunami"].sum()))

    st.subheader("Dataset Preview")
    st.dataframe(filtered_df.head(15))

# =================================================
# TIME-BASED TRENDS
# =================================================
elif page == "Time-Based Trends":
    st.title("📈 Time-Based Trends")

    yearly_events = filtered_df.groupby("Year").size()
    yearly_tsunami = filtered_df.groupby("Year")["tsunami"].sum()

    fig, ax = plt.subplots(figsize=(10, 5))
    fig.patch.set_facecolor("black")
    ax.set_facecolor("black")

    if event_type in ["All Events", "Earthquakes Only"]:
        eq_df = filtered_df[filtered_df["tsunami"] == 0]
        eq_year = eq_df.groupby("Year").size()
        ax.plot(
            eq_year.index,
            eq_year.values,
            color=eq_color,
            linewidth=2,
            label="Earthquakes",
        )

    if event_type in ["All Events", "Tsunamis Only"]:
        ts_df = filtered_df[filtered_df["tsunami"] == 1]
        ts_year = ts_df.groupby("Year").size()
        ax.plot(
            ts_year.index,
            ts_year.values,
            color=tsunami_color,
            linestyle="--",
            linewidth=2,
            label="Tsunamis",
        )

    ax.legend()
    st.pyplot(fig)

# =================================================
# MAGNITUDE & DEPTH
# =================================================
elif page == "Magnitude & Depth":
    st.title("📊 Magnitude & Depth Distribution")

    # =================================================
    # EVENT MODE FLAGS (CRITICAL)
    # =================================================
    is_all = event_type == "All Events"
    is_eq = event_type == "Earthquakes Only"
    is_ts = event_type == "Tsunamis Only"

    col1, col2 = st.columns(2)

    # =================================================
    # MAGNITUDE DISTRIBUTION
    # =================================================
    with col1:
        fig, ax = plt.subplots(figsize=(5, 4))
        fig.patch.set_facecolor("black")
        ax.set_facecolor("black")

        if is_all:
            sns.histplot(
                data=filtered_df[filtered_df["tsunami"] == 0],
                x="magnitude",
                bins=30,
                color=eq_color,
                alpha=0.6,
                label="Earthquakes",
                ax=ax,
            )
            sns.histplot(
                data=filtered_df[filtered_df["tsunami"] == 1],
                x="magnitude",
                bins=30,
                color=tsunami_color,
                alpha=0.6,
                label="Tsunamis",
                ax=ax,
            )
        elif is_eq:
            sns.histplot(
                data=filtered_df[filtered_df["tsunami"] == 0],
                x="magnitude",
                bins=30,
                color=eq_color,
                alpha=0.6,
                label="Earthquakes",
                ax=ax,
            )
        elif is_ts:
            sns.histplot(
                data=filtered_df[filtered_df["tsunami"] == 1],
                x="magnitude",
                bins=30,
                color=tsunami_color,
                alpha=0.6,
                label="Tsunamis",
                ax=ax,
            )

        ax.set_title("Magnitude Distribution", color="white")
        ax.set_xlabel("Magnitude", color="white")
        ax.set_ylabel("Count", color="white")
        ax.tick_params(colors="white")

        if is_all:
            ax.legend(facecolor="black", edgecolor="white", labelcolor="white")

        st.pyplot(fig)

    # =================================================
    # DEPTH DISTRIBUTION
    # =================================================
    with col2:
        fig, ax = plt.subplots(figsize=(5, 4))
        fig.patch.set_facecolor("black")
        ax.set_facecolor("black")

        if is_all:
            sns.histplot(
                data=filtered_df[filtered_df["tsunami"] == 0],
                x="depth",
                bins=30,
                color=eq_color,
                alpha=0.6,
                label="Earthquakes",
                ax=ax,
            )
            sns.histplot(
                data=filtered_df[filtered_df["tsunami"] == 1],
                x="depth",
                bins=30,
                color=tsunami_color,
                alpha=0.6,
                label="Tsunamis",
                ax=ax,
            )
        elif is_eq:
            sns.histplot(
                data=filtered_df[filtered_df["tsunami"] == 0],
                x="depth",
                bins=30,
                color=eq_color,
                alpha=0.6,
                label="Earthquakes",
                ax=ax,
            )
        elif is_ts:
            sns.histplot(
                data=filtered_df[filtered_df["tsunami"] == 1],
                x="depth",
                bins=30,
                color=tsunami_color,
                alpha=0.6,
                label="Tsunamis",
                ax=ax,
            )

        ax.set_title("Depth Distribution", color="white")
        ax.set_xlabel("Depth (km)", color="white")
        ax.set_ylabel("Count", color="white")
        ax.tick_params(colors="white")

        if is_all:
            ax.legend(facecolor="black", edgecolor="white", labelcolor="white")

        st.pyplot(fig)

# =================================================
# TSUNAMI COMPARISON
# =================================================
elif page == "Tsunami Comparison":
    st.title("⚖️ Tsunami vs Earthquake Comparison")

    if event_type != "All Events":
        st.warning("Switch to **All Events** to enable comparison.")
    else:
        fig, ax = plt.subplots(1, 2, figsize=(12, 5))

        # Enforce black background
        fig.patch.set_facecolor("black")
        for a in ax:
            a.set_facecolor("black")

        # -----------------------------
        # Magnitude Comparison
        # -----------------------------
        sns.boxplot(
            x="tsunami",
            y="magnitude",
            hue="tsunami",
            data=filtered_df,
            palette={0: eq_color, 1: tsunami_color},  # Earthquakes  # Tsunamis
            legend=False,
            ax=ax[0],
        )

        ax[0].set_title("Magnitude", color="white")
        ax[0].set_xlabel("Event Type", color="white")
        ax[0].set_ylabel("Magnitude", color="white")
        ax[0].set_xticklabels(["Earthquake", "Tsunami"], color="white")

        # -----------------------------
        # Depth Comparison
        # -----------------------------
        sns.boxplot(
            x="tsunami",
            y="depth",
            hue="tsunami",
            data=filtered_df,
            palette={0: eq_color, 1: tsunami_color},
            legend=False,
            ax=ax[1],
        )

        ax[1].set_title("Depth", color="white")
        ax[1].set_xlabel("Event Type", color="white")
        ax[1].set_ylabel("Depth (km)", color="white")
        ax[1].set_xticklabels(["Earthquake", "Tsunami"], color="white")

        st.pyplot(fig)

# =================================================
# GEOGRAPHIC DISTRIBUTION
# =================================================
elif page == "Geographic Distribution":
    st.title("🗺️ Geographic Distribution")

    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor("black")
    ax.set_facecolor("black")

    if event_type == "All Events":
        ax.scatter(
            df[df["tsunami"] == 0]["longitude"],
            df[df["tsunami"] == 0]["latitude"],
            s=df[df["tsunami"] == 0]["magnitude"] * 4,
            color=eq_color,
            alpha=0.6,
            label="Earthquakes",
        )
        ax.scatter(
            df[df["tsunami"] == 1]["longitude"],
            df[df["tsunami"] == 1]["latitude"],
            s=df[df["tsunami"] == 1]["magnitude"] * 4,
            color=tsunami_color,
            alpha=0.8,
            label="Tsunamis",
        )
    else:
        ax.scatter(
            filtered_df["longitude"],
            filtered_df["latitude"],
            s=filtered_df["magnitude"] * 4,
            color=tsunami_color if event_type == "Tsunamis Only" else eq_color,
            alpha=0.7,
        )

    ax.legend()
    st.pyplot(fig)

# =================================================
# CORRELATION ANALYSIS
# =================================================
elif page == "Correlation Analysis":
    st.title("🔗 Correlation Heatmap")

    numeric_df = filtered_df.select_dtypes(include=["int64", "float64"])
    corr = numeric_df.corr().round(2)  # round to 2 decimals

    fig, ax = plt.subplots(figsize=(8, 6))
    fig.patch.set_alpha(0)

    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",  # enforce 2 decimal places
        cmap="coolwarm",
        linewidths=0.5,
        annot_kws={"size": 8},  # reduce number font size
        ax=ax,
    )

    st.pyplot(fig)

# =================================================
# INSIGHTS
# =================================================
elif page == "Insights":
    st.title("🧠 Insights")

    st.markdown(
        f"""
### Active Selection
- **Mode:** {event_type}
- **Records:** {filtered_df.shape[0]}

### Key Findings
- Tsunami events cluster at **high magnitude & shallow depth**
- Earthquake-only mode reveals frequent low-risk seismicity
- Strong geographic concentration along tectonic boundaries
- Magnitude strongly correlates with tsunami likelihood

### Risk Indicators
- Magnitude ≥ **7.5**
- Depth ≤ **70 km**
- Coastal subduction zones
"""
    )
