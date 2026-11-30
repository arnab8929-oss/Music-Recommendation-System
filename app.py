import streamlit as st
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Music Recommendation System",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 Music Recommendation System")
st.write("Discover music similar to your favourite songs.")

# --------------------------------
# LOAD DATASET
# --------------------------------

@st.cache_data
def load_data(file):
    return pd.read_excel(file)

uploaded_file = st.sidebar.file_uploader(
    "Upload Music Dataset",
    type=["xlsx"]
)

try:
    if uploaded_file is not None:
        df = load_data(uploaded_file)
    else:
        df = load_data("music_dataset_500.xlsx")

except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()

# Required columns
FEATURES = [
    "Artist",
    "Genre",
    "Mood",
    "Language",
    "Style"
]

required_columns = ["Music_ID", "Song"] + FEATURES

if not all(col in df.columns for col in required_columns):
    st.error("Dataset is missing one or more required columns.")
    st.stop()

# Clean missing values
for col in FEATURES:
    df[col] = df[col].fillna("Unknown").astype(str)

df["Song"] = df["Song"].fillna("Unknown").astype(str)
df["Music_ID"] = df["Music_ID"].fillna(-1)

# --------------------------------
# FEATURE WEIGHTS
# --------------------------------

WEIGHTS = {
    "Artist": 0.15,
    "Genre": 0.30,
    "Mood": 0.25,
    "Language": 0.10,
    "Style": 0.20
}

# --------------------------------
# FEATURE VECTORIZATION
# --------------------------------

def create_vectors(data):

    feature_vectors = []

    for feature in FEATURES:

        encoded = pd.get_dummies(
            data[feature],
            prefix=feature,
            dtype=float
        )

        # Square root weighting ensures
        # dot product contributes weight linearly.
        encoded = encoded * np.sqrt(WEIGHTS[feature])

        feature_vectors.append(encoded)

    vectors = pd.concat(
        feature_vectors,
        axis=1
    )

    return vectors


vectors = create_vectors(df)

# --------------------------------
# COSINE SIMILARITY
# --------------------------------

similarity_matrix = cosine_similarity(vectors)

# --------------------------------
# RECOMMENDATION FUNCTION
# --------------------------------

def recommend_music(song_index, threshold, top_n):

    scores = similarity_matrix[song_index]

    recommendations = []

    for index, score in enumerate(scores):

        # Exclude selected song
        if index == song_index:
            continue

        # Apply similarity threshold
        if score >= threshold:

            recommendations.append({
                "Song": df.iloc[index]["Song"],
                "Artist": df.iloc[index]["Artist"],
                "Genre": df.iloc[index]["Genre"],
                "Mood": df.iloc[index]["Mood"],
                "Language": df.iloc[index]["Language"],
                "Similarity": round(score * 100, 2)
            })

    result = pd.DataFrame(recommendations)

    if not result.empty:

        result = result.sort_values(
            by="Similarity",
            ascending=False
        )

        result = result.drop_duplicates(
            subset=["Song", "Artist"]
        )

        result = result.head(top_n)

    return result


# --------------------------------
# SIDEBAR SETTINGS
# --------------------------------

st.sidebar.header("Recommendation Settings")

threshold = st.sidebar.slider(
    "Similarity Threshold (%)",
    min_value=10,
    max_value=100,
    value=70,
    step=5
)

top_n = st.sidebar.slider(
    "Number of Recommendations",
    min_value=1,
    max_value=20,
    value=10
)

# --------------------------------
# DATASET INFORMATION
# --------------------------------

st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Songs", len(df))
col2.metric("Unique Artists", df["Artist"].nunique())
col3.metric("Genres", df["Genre"].nunique())

st.divider()

# --------------------------------
# SONG SELECTION
# --------------------------------

st.subheader("Find Similar Music")

song_options = list(range(len(df)))

selected_index = st.selectbox(
    "Select a song",
    options=song_options,
    format_func=lambda i: (
        f"{df.iloc[i]['Song']} - {df.iloc[i]['Artist']}"
    )
)

selected_song = df.iloc[selected_index]

# Display selected song details
st.info(
    f"Selected: {selected_song['Song']} | "
    f"Artist: {selected_song['Artist']} | "
    f"Genre: {selected_song['Genre']} | "
    f"Mood: {selected_song['Mood']}"
)

# --------------------------------
# GENERATE RECOMMENDATIONS
# --------------------------------

if st.button("🔍 Recommend Similar Music", type="primary"):

    result = recommend_music(
        selected_index,
        threshold / 100,
        top_n
    )

    st.subheader("Recommended Songs")

    if result.empty:

        st.warning(
            "No similar songs found. "
            "Try lowering the similarity threshold."
        )

    else:

        st.success(
            f"Found {len(result)} similar songs!"
        )

        st.dataframe(
            result,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Similarity": st.column_config.ProgressColumn(
                    "Similarity Score",
                    min_value=0,
                    max_value=100,
                    format="%.2f%%"
                )
            }
        )

        # Download recommendations
        csv = result.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Recommendations",
            data=csv,
            file_name="music_recommendations.csv",
            mime="text/csv"
        )

# --------------------------------
# DATASET PREVIEW
# --------------------------------

with st.expander("Explore Music Dataset"):

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
