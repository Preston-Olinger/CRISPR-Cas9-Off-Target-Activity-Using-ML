import streamlit as st
import pandas as pd
import plotly.express as px

# --- Feature Engineering Functions ---

def hamming_distance(seq1, seq2):
    return sum(base1 != base2 for base1, base2 in zip(seq1, seq2))

def mismatch_map(seq1, seq2):
    return [1 if b1 != b2 else 0 for b1, b2 in zip(seq1, seq2)]

def seed_region_mismatch_count(mismatch_vector, seed_size=8):
    return sum(mismatch_vector[-seed_size:])

# --- Load and Prepare Data ---

@st.cache_data
def load_data():
    df = pd.read_csv("circle_seq.csv")
    
    # Compute features (same as in your notebook)
    df["hamming_distance"] = df.apply(
        lambda row: hamming_distance(row["sgRNA_seq"], row["off_seq"]),
        axis=1
    )
    
    df["mismatch_vector"] = df.apply(
        lambda row: mismatch_map(row["sgRNA_seq"], row["off_seq"]),
        axis=1
    )
    
    df["seed_mismatches"] = df["mismatch_vector"].apply(seed_region_mismatch_count)
    
    return df

df = load_data()

st.title("🔬 CRISPR-Cas9 Off-Target Exploration Dashboard")
st.write("Interactively explore how mismatch patterns influence CRISPR cutting efficiency.")

# --- Sidebar Filters ---
st.sidebar.header("Filters")

# 1) Select Guide RNA
all_guides = df["sgRNA_seq"].unique()
selected_guide = st.sidebar.selectbox("Select sgRNA Sequence", all_guides)

df_filtered = df[df["sgRNA_seq"] == selected_guide]

# 2) Filter by Total Mismatches
max_hamming = int(df_filtered["hamming_distance"].max())
hamming_range = st.sidebar.slider(
    "Mismatch Count (Hamming Distance)",
    min_value=0,
    max_value=max_hamming,
    value=(0, max_hamming),
)

df_filtered = df_filtered[
    (df_filtered["hamming_distance"] >= hamming_range[0]) &
    (df_filtered["hamming_distance"] <= hamming_range[1])
]

# 3) Filter by Seed Region Mismatches
max_seed = int(df_filtered["seed_mismatches"].max())
seed_range = st.sidebar.slider(
    "Seed Region Mismatches (last 8 bp)",
    min_value=0,
    max_value=max_seed,
    value=(0, max_seed),
)

df_filtered = df_filtered[
    (df_filtered["seed_mismatches"] >= seed_range[0]) &
    (df_filtered["seed_mismatches"] <= seed_range[1])
]

st.write(f"### Showing {len(df_filtered):,} matching sites for selected filters")

# --- Visualizations ---

# Scatter plot: mismatch count vs cleavage strength
fig = px.scatter(
    df_filtered,
    x="hamming_distance",
    y="Read_normalised",
    color="seed_mismatches",
    labels={"hamming_distance": "Total Mismatches", "Read_normalised": "Cutting Strength"},
    title="Mismatch Count vs Cutting Strength (Colored by Seed Mismatch Count)"
)
st.plotly_chart(fig, use_container_width=True)

# Boxplot: effect of seed mismatches
fig2 = px.box(
    df_filtered,
    x="seed_mismatches",
    y="Read_normalised",
    title="Effect of Seed Region Mismatch Count"
)
st.plotly_chart(fig2, use_container_width=True)
