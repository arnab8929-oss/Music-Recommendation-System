# 🎵 Music Recommendation System

A simple **Content-Based Music Recommendation System** built using Python and Streamlit. The application recommends similar songs by comparing their characteristics, such as artist, genre, mood, language, and music style.

The system uses One-Hot Encoding, Feature Weighting, and Cosine Similarity to calculate how similar two music records are.

## 📌 Project Overview

The main objective of this project is to develop a recommendation system that can identify and suggest music based on the characteristics of a selected song.

Users can select a song from the available dataset, and the system compares it with other songs to find the most similar records.

The application also allows users to adjust the similarity threshold and choose the number of recommendations.

## ✨ Features

- Excel dataset integration.
- Interactive Streamlit interface.
- Song selection from the available music collection.
- Automatic feature extraction.
- One-Hot Encoding of categorical features.
- Weighted feature representation.
- Cosine Similarity calculation.
- Adjustable similarity threshold.
- Top-N song recommendations.
- Similarity scores displayed as percentages.
- Download recommendations as CSV.
- Dataset preview.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Dataset loading and processing |
| NumPy | Numerical operations |
| Scikit-learn | Cosine Similarity calculation |
| Streamlit | Web application interface |
| Excel | Music dataset storage |

## 📂 Dataset Description

The project uses an Excel dataset named `music_dataset_500.xlsx`, containing 500 music records.

The dataset includes the following attributes:

| Column | Description |
|---|---|
| Music_ID | Unique identifier of each song |
| Song | Song name |
| Artist | Artist name |
| Genre | Music genre |
| Mood | Mood of the song |
| Language | Song language |
| Release_Year | Release year |
| Style | Specific music style |
| Record_Type | Identifies reference and synthetic demo records |

**Note:** The dataset contains 60 reference song examples and 440 synthetic demo records created for project development and testing.

## ⚙️ Recommendation Approach

The system follows a content-based recommendation approach.

### 1. Data Loading

The Excel dataset is loaded using Pandas and stored in a DataFrame.

### 2. Feature Extraction

The system extracts five important features from each song:

- Artist
- Genre
- Mood
- Language
- Style

### 3. One-Hot Encoding

Categorical values are converted into numerical representations using One-Hot Encoding.

For example:

| Genre | Pop | Rock | Jazz |
|---|---:|---:|---:|
| Song A | 1 | 0 | 0 |
| Song B | 0 | 1 | 0 |
| Song C | 0 | 0 | 1 |

The encoded features are combined to create one overall numerical vector for each song.

### 4. Feature Weighting

Different features are assigned different weights based on their importance.

| Feature | Weight |
|---|---:|
| Artist | 0.15 |
| Genre | 0.30 |
| Mood | 0.25 |
| Language | 0.10 |
| Style | 0.20 |

The encoded vectors are multiplied by the square root of their respective feature weights.

This allows the system to give different importance to different music characteristics.

### 5. Cosine Similarity

Cosine Similarity is used to calculate the similarity between two numerical song vectors.

The formula is:

Similarity(A, B) = (A · B) / (||A|| × ||B||)

Where:

- A and B represent two song vectors.
- A · B represents their dot product.
- ||A|| and ||B|| represent their vector magnitudes.

The resulting score ranges from 0 to 1 for our non-negative feature vectors.

### 6. Threshold Filtering

The calculated similarity score is compared with the threshold selected by the user.

For example, if the threshold is 70%, only songs having a similarity score greater than or equal to 70% are considered for recommendation.

### 7. Recommendation Output

The matching songs are sorted according to their similarity scores, and the highest-scoring songs are displayed first.

Users can also download the recommendation results as a CSV file.

## 🔄 Application Workflow

1. Load the music dataset.
2. Select a song.
3. Extract its features.
4. Convert categorical features into numerical vectors.
5. Apply feature weights.
6. Calculate cosine similarity with other songs.
7. Apply the selected similarity threshold.
8. Sort and display recommended songs.

## 📁 Project Structure

```text
Music-Recommendation-System/
│
├── app.py
├── music_dataset_500.xlsx
├── requirements.txt
└── README.md
```

## 🚀 Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Music-Recommendation-System.git
```

### Step 2: Navigate to the project directory

```bash
cd Music-Recommendation-System
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 📦 Requirements

The project requires the following Python libraries:

```text
streamlit
pandas
numpy
scikit-learn
openpyxl
```

## 🌐 Deployment

The application can be deployed using **Streamlit Community Cloud**.

Deployment steps:

1. Upload the project files to a GitHub repository.
2. Connect the repository to Streamlit Community Cloud.
3. Select `app.py` as the main application file.
4. Deploy the application.

Deployment Guide: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## 🔮 Future Improvements

- Integrate real music audio features.
- Include tempo, energy, and danceability.
- Improve recommendation quality with additional features.
- Integrate music streaming APIs.
- Add song preview and album artwork.
- Explore more advanced recommendation algorithms.

## 🎯 Learning Outcomes

Through this project, I explored:

- Data preprocessing using Pandas.
- Categorical data encoding.
- Numerical vector representation.
- Feature weighting.
- Dot product and vector magnitude.
- Cosine Similarity.
- Content-Based Recommendation Systems.
- Building interactive applications using Streamlit.

## 👨‍💻 Author

**Arnab Das**

GitHub: https://github.com/arnab8929-oss

LinkedIn: https://www.linkedin.com/in/arnab-das-b567a62b6

---

*This project is developed for learning and understanding the basic concepts of recommendation systems using Python and mathematical similarity calculations.*
