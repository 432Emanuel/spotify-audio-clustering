"""
Helper functions for Moosic Playlist Clustering Dashboard
Business-oriented functions for data loading, metrics, and interpretation
"""

import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_algorithm_data(algorithm_name):
    """
    Load clustering results for the selected algorithm.
    Automatically detects cluster count from CSV files in dashboard/data/.
    """
    # Mapping algorithm -> filename in dashboard/data/
    file_map = {
        "K-Means": "kmeans_results.csv",
        "Bisecting K-Means": "bisecting_kmeans_final_playlists.csv",
        "DBSCAN": "dbscan_results.csv",
        "Hierarchical Clustering": "hierarchical_results_clean.csv"
    }

    filename = file_map.get(algorithm_name)
    if not filename:
        return None

    filepath = os.path.join(DATA_DIR, filename)

    # Check if file exists
    if not os.path.exists(filepath):
        print(f"Info: {filepath} not found. Falling back to built-in sample data.")
        return get_embedded_data(algorithm_name)

    try:
        df = pd.read_csv(filepath)

        # Log cluster detection
        if 'cluster_id' in df.columns:
            n_clusters = df['cluster_id'].nunique()
            n_outliers = len(df[df['cluster_id'] == -1]) if -1 in df['cluster_id'].values else 0
            print(f"✅ Loaded {len(df)} rows from {filepath}")
            print(f"   Detected {n_clusters} clusters" + (f" + {n_outliers} outliers" if n_outliers > 0 else ""))

        return validate_and_clean_data(df)
    except Exception as e:
        print(f"Error loading {filepath}: {e}")
        return get_embedded_data(algorithm_name)


def get_embedded_data(algorithm_name):
    """
    Returns built-in sample clustering data as fallback.
    """
    # K-Means data
    kmeans_data = {
        'algorithm': ['kmeans'] * 15,
        'cluster_id': [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4],
        'playlist_name': [
            'High Energy Workout', 'High Energy Workout', 'High Energy Workout',
            'Chill Vibes', 'Chill Vibes', 'Chill Vibes',
            'Dark & Moody', 'Dark & Moody', 'Dark & Moody',
            'Party Hits', 'Party Hits', 'Party Hits',
            'Acoustic Morning', 'Acoustic Morning', 'Acoustic Morning'
        ],
        'track_name': [
            'Electric Pulse', 'Fire Storm', 'Wild Heart',
            'Ocean Waves', 'Crystal Rain', 'Summer Vibes',
            'Dark Horizon', 'Shadow Dance', 'Silent Storm',
            'Neon Lights', 'Golden Hour', 'Starlight Serenade',
            'Midnight Dreams', 'Velvet Sky', 'Silver Moon'
        ],
        'artist_name': [
            'The Dreamers', 'Firestorm', 'Wild Ones',
            'Ocean Drive', 'Crystal Method', 'Sunset Collective',
            'Night Riders', 'Shadow Force', 'Silent Echo',
            'Neon Pulse', 'Golden Boys', 'Stargazer',
            'The Dreamers', 'Velvet Revolution', 'Silver Linings'
        ],
        'spotify_url': [
            'https://open.spotify.com/track/1', 'https://open.spotify.com/track/2', 'https://open.spotify.com/track/3',
            'https://open.spotify.com/track/4', 'https://open.spotify.com/track/5', 'https://open.spotify.com/track/6',
            'https://open.spotify.com/track/7', 'https://open.spotify.com/track/8', 'https://open.spotify.com/track/9',
            'https://open.spotify.com/track/10', 'https://open.spotify.com/track/11', 'https://open.spotify.com/track/12',
            'https://open.spotify.com/track/13', 'https://open.spotify.com/track/14', 'https://open.spotify.com/track/15'
        ],
        'energy': [0.9, 0.95, 0.88, 0.3, 0.25, 0.35, 0.4, 0.35, 0.45, 0.85, 0.82, 0.9, 0.4, 0.35, 0.38],
        'valence': [0.8, 0.75, 0.82, 0.6, 0.55, 0.7, 0.2, 0.15, 0.25, 0.9, 0.88, 0.85, 0.7, 0.75, 0.72],
        'tempo': [140.0, 145.0, 138.0, 90.0, 85.0, 95.0, 100.0, 105.0, 98.0, 128.0, 125.0, 130.0, 80.0, 75.0, 78.0],
        'danceability': [0.85, 0.9, 0.88, 0.5, 0.45, 0.55, 0.4, 0.35, 0.38, 0.92, 0.9, 0.88, 0.5, 0.45, 0.48],
        'acousticness': [0.1, 0.05, 0.08, 0.7, 0.8, 0.6, 0.5, 0.6, 0.55, 0.1, 0.12, 0.08, 0.8, 0.85, 0.82],
        'speechiness': [0.05, 0.03, 0.04, 0.1, 0.08, 0.12, 0.15, 0.2, 0.18, 0.1, 0.08, 0.12, 0.05, 0.04, 0.06],
        'instrumentalness': [0.2, 0.1, 0.15, 0.3, 0.4, 0.25, 0.5, 0.6, 0.55, 0.05, 0.08, 0.1, 0.1, 0.08, 0.12]
    }

    # DBSCAN data
    dbscan_data = {
        'algorithm': ['dbscan'] * 12,
        'cluster_id': [0, 0, 0, 1, 1, 1, 2, 2, 2, -1, -1, -1],
        'playlist_name': [
            'Dense Electronic', 'Dense Electronic', 'Dense Electronic',
            'Dense Acoustic', 'Dense Acoustic', 'Dense Acoustic',
            'Dense High Energy', 'Dense High Energy', 'Dense High Energy',
            'Outlier', 'Outlier', 'Outlier'
        ],
        'track_name': [
            'Electric Pulse', 'Neon Lights', 'Crystal Rain',
            'Ocean Waves', 'Midnight Dreams', 'Velvet Sky',
            'Fire Storm', 'Wild Heart', 'Golden Hour',
            'Broken Chains', 'Shadow Dance', 'Thunder Road'
        ],
        'artist_name': [
            'The Dreamers', 'Neon Pulse', 'Crystal Method',
            'Ocean Drive', 'The Dreamers', 'Velvet Revolution',
            'Firestorm', 'Wild Ones', 'Golden Boys',
            'Chain Breakers', 'Shadow Force', 'Thunderbolt'
        ],
        'spotify_url': [
            'https://open.spotify.com/track/1', 'https://open.spotify.com/track/2', 'https://open.spotify.com/track/3',
            'https://open.spotify.com/track/4', 'https://open.spotify.com/track/5', 'https://open.spotify.com/track/6',
            'https://open.spotify.com/track/7', 'https://open.spotify.com/track/8', 'https://open.spotify.com/track/9',
            'https://open.spotify.com/track/10', 'https://open.spotify.com/track/11', 'https://open.spotify.com/track/12'
        ],
        'energy': [0.85, 0.88, 0.82, 0.3, 0.28, 0.32, 0.92, 0.95, 0.9, 0.6, 0.55, 0.5],
        'valence': [0.8, 0.82, 0.78, 0.65, 0.62, 0.68, 0.88, 0.9, 0.85, 0.4, 0.35, 0.3],
        'tempo': [130.0, 128.0, 132.0, 85.0, 82.0, 88.0, 145.0, 148.0, 142.0, 110.0, 115.0, 120.0],
        'danceability': [0.82, 0.85, 0.8, 0.48, 0.45, 0.5, 0.9, 0.92, 0.88, 0.6, 0.55, 0.5],
        'acousticness': [0.2, 0.15, 0.18, 0.75, 0.8, 0.72, 0.05, 0.03, 0.08, 0.4, 0.45, 0.5],
        'speechiness': [0.1, 0.08, 0.12, 0.08, 0.06, 0.1, 0.05, 0.03, 0.08, 0.2, 0.25, 0.3],
        'instrumentalness': [0.3, 0.25, 0.35, 0.2, 0.15, 0.25, 0.1, 0.08, 0.12, 0.5, 0.6, 0.7]
    }

    # Hierarchical Clustering data
    hierarchical_data = {
        'algorithm': ['hierarchical'] * 12,
        'cluster_id': [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3],
        'playlist_name': [
            'Electronic - Main', 'Electronic - Main', 'Electronic - Main',
            'Acoustic - Main', 'Acoustic - Main', 'Acoustic - Main',
            'High Energy - Main', 'High Energy - Main', 'High Energy - Main',
            'Alternative Mix', 'Alternative Mix', 'Alternative Mix'
        ],
        'track_name': [
            'Electric Pulse', 'Neon Lights', 'Crystal Rain',
            'Ocean Waves', 'Midnight Dreams', 'Velvet Sky',
            'Fire Storm', 'Wild Heart', 'Golden Hour',
            'Summer Vibes', 'Silver Moon', 'Starlight Serenade'
        ],
        'artist_name': [
            'The Dreamers', 'Neon Pulse', 'Crystal Method',
            'Ocean Drive', 'The Dreamers', 'Velvet Revolution',
            'Firestorm', 'Wild Ones', 'Golden Boys',
            'Sunset Collective', 'Silver Linings', 'Stargazer'
        ],
        'spotify_url': [
            'https://open.spotify.com/track/1', 'https://open.spotify.com/track/2', 'https://open.spotify.com/track/3',
            'https://open.spotify.com/track/4', 'https://open.spotify.com/track/5', 'https://open.spotify.com/track/6',
            'https://open.spotify.com/track/7', 'https://open.spotify.com/track/8', 'https://open.spotify.com/track/9',
            'https://open.spotify.com/track/10', 'https://open.spotify.com/track/11', 'https://open.spotify.com/track/12'
        ],
        'energy': [0.85, 0.88, 0.82, 0.3, 0.28, 0.32, 0.92, 0.95, 0.9, 0.6, 0.55, 0.58],
        'valence': [0.8, 0.82, 0.78, 0.65, 0.62, 0.68, 0.88, 0.9, 0.85, 0.7, 0.65, 0.68],
        'tempo': [130.0, 128.0, 132.0, 85.0, 82.0, 88.0, 145.0, 148.0, 142.0, 100.0, 105.0, 102.0],
        'danceability': [0.82, 0.85, 0.8, 0.48, 0.45, 0.5, 0.9, 0.92, 0.88, 0.65, 0.6, 0.62],
        'acousticness': [0.2, 0.15, 0.18, 0.75, 0.8, 0.72, 0.05, 0.03, 0.08, 0.4, 0.45, 0.42],
        'speechiness': [0.1, 0.08, 0.12, 0.08, 0.06, 0.1, 0.05, 0.03, 0.08, 0.15, 0.18, 0.2],
        'instrumentalness': [0.3, 0.25, 0.35, 0.2, 0.15, 0.25, 0.1, 0.08, 0.12, 0.3, 0.35, 0.32]
    }

    # Return the appropriate dataset
    if algorithm_name == "K-Means":
        return pd.DataFrame(kmeans_data)
    elif algorithm_name == "DBSCAN":
        return pd.DataFrame(dbscan_data)
    elif algorithm_name == "Hierarchical Clustering":
        return pd.DataFrame(hierarchical_data)
    else:
        return None


def validate_and_clean_data(df):
    """
    Validate and clean loaded data.
    Handles missing columns gracefully.
    """
    # Check required columns
    required_columns = ['algorithm', 'cluster_id', 'track_name', 'artist_name', 'spotify_url']
    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        print(f"Warning: Missing columns: {missing_columns}")
        return None

    # Fill optional columns with default values
    optional_defaults = {
        'playlist_name': 'Unknown Playlist',
        'energy': 0.5,
        'valence': 0.5,
        'tempo': 120.0,
        'danceability': 0.5,
        'acousticness': 0.5,
        'speechiness': 0.5,
        'instrumentalness': 0.0,
        'liveness': 0.2,
        'loudness': -10.0
    }

    for col, default_val in optional_defaults.items():
        if col not in df.columns:
            df[col] = default_val
        else:
            # Fill missing values
            if df[col].isna().any():
                if isinstance(default_val, str):
                    df[col] = df[col].fillna(default_val)
                else:
                    df[col] = df[col].fillna(default_val)

    # Replace NaN in spotify_url with empty strings
    df['spotify_url'] = df['spotify_url'].fillna('')

    return df


def get_cluster_summary(df):
    """
    Create a summary of all clusters/playlists.
    """
    if df is None or df.empty:
        return pd.DataFrame()

    summary = df.groupby('cluster_id').agg({
        'track_name': 'count',
        'energy': 'mean',
        'valence': 'mean',
        'tempo': 'mean'
    }).reset_index()

    summary.columns = ['cluster_id', 'song_count', 'avg_energy', 'avg_valence', 'avg_tempo']

    # Optional: Add playlist name
    if 'playlist_name' in df.columns:
        playlist_names = df.groupby('cluster_id')['playlist_name'].first()
        summary['playlist_name'] = summary['cluster_id'].map(playlist_names)

    return summary


def get_overall_metrics(df):
    """
    Calculate key metrics for the entire dataset.
    """
    if df is None or df.empty:
        return {
            'n_clusters': 0,
            'n_songs': 0,
            'avg_cluster_size': 0,
            'n_outliers': 0
        }

    metrics = {}

    # Number of clusters (excluding outliers)
    clusters = df[df['cluster_id'] != -1]['cluster_id'].unique()
    metrics['n_clusters'] = len(clusters)

    # Total number of songs
    metrics['n_songs'] = len(df)

    # Average cluster size (excluding outliers)
    if metrics['n_clusters'] > 0:
        cluster_sizes = df[df['cluster_id'] != -1].groupby('cluster_id').size()
        metrics['avg_cluster_size'] = cluster_sizes.mean()
    else:
        metrics['avg_cluster_size'] = 0

    # Number of outliers (if cluster_id = -1)
    if -1 in df['cluster_id'].values:
        metrics['n_outliers'] = len(df[df['cluster_id'] == -1])
    else:
        metrics['n_outliers'] = 0

    return metrics


def show_business_context(algorithm_name):
    """
    Show business context: what this algorithm does for Moosic
    """
    contexts = {
        "Bisecting K-Means": """
        This prototype explores whether songs can be grouped into usable playlist candidates using iterative refinement clustering.

        <strong>For Moosic:</strong> Bisecting K-Means often produces more balanced and well-separated playlists than standard K-Means by avoiding poor initial assignments. This could improve the quality of automated playlist generation, providing better first-pass candidates for music experts to refine.
        """,
        "K-Means": """
        This prototype explores whether songs can be grouped into usable playlist candidates based on audio feature similarity.

        <strong>For Moosic:</strong> This could help automate first-pass playlist generation, allowing music experts to focus on fine-tuning rather than starting from scratch. The algorithm creates stable, predictable groupings based on energy, mood, and tempo.
        """,
        "DBSCAN": """
        This prototype explores whether songs can be automatically grouped based on local density patterns in audio features.

        <strong>For Moosic:</strong> This approach could help identify both natural song groupings and outliers that don't fit well. It's particularly useful for discovering distinct playlist themes without specifying the number of playlists upfront.
        """,
        "Hierarchical Clustering": """
        This prototype explores whether songs can be organized into a hierarchical playlist structure based on audio similarity.

        <strong>For Moosic:</strong> This reveals the natural relationships between songs, from broad categories to specific sub-genres. It could help music experts understand the structure of the music collection and create playlist taxonomies.
        """
    }

    import streamlit as st
    st.markdown(f'<div class="info-box">{contexts.get(algorithm_name, "")}</div>', unsafe_allow_html=True)


def show_algorithm_description(algorithm_name):
    """
    Show algorithm description in sidebar
    """
    descriptions = {
        "Bisecting K-Means": """
        **What it's good at:**

        • Creating balanced, well-separated playlists
        • Avoiding poor initial cluster assignments
        • Often outperforms standard K-Means

        **Why it matters for Moosic:**
        Iterative refinement typically produces higher-quality playlist candidates that need less human correction.
        """,
        "K-Means": """
        **What it's good at:**

        • Creating stable, predictable groupings
        • Working well with evenly-sized clusters
        • Serving as a reliable baseline approach

        **Why it matters for Moosic:**
        Consistent results make it easier to validate and iterate on playlist quality.
        """,
        "DBSCAN": """
        **What it's good at:**

        • Finding natural groupings automatically
        • Identifying songs that don't fit well
        • Working with irregular cluster shapes

        **Why it matters for Moosic:**
        Can discover unexpected playlist themes and flag songs that need human review.
        """,
        "Hierarchical Clustering": """
        **What it's good at:**

        • Revealing natural structure in data
        • Showing relationships between playlists
        • Working without specifying cluster count

        **Why it matters for Moosic:**
        Helps understand the music collection's organization and create playlist hierarchies.
        """
    }

    import streamlit as st
    st.markdown(descriptions.get(algorithm_name, ""))


def show_feature_explanation():
    """
    Show why these audio features matter for playlist creation
    """
    explanation = """
    <div class="feature-box">

    <strong>Energy</strong> — Intensity and activity level<br>
    High energy songs work well for workout or party playlists; low energy suits chill or study moods.

    <strong>Valence</strong> — Emotional positivity<br>
    High valence sounds upbeat and happy; low valence sounds melancholic or serious. This helps match playlists to emotional contexts.

    <strong>Tempo</strong> — Speed of the music<br>
    Fast tempo (120+ BPM) suits energetic activities; slow tempo (< 100 BPM) works for relaxation.

    <strong>Danceability</strong> — Movement potential<br>
    Higher values indicate songs that make people want to move—useful for party or workout playlists.

    <strong>Acousticness</strong> — Acoustic vs. electronic<br>
    Helps distinguish between intimate acoustic sessions and produced electronic tracks.

    </div>
    """

    import streamlit as st
    st.markdown(explanation, unsafe_allow_html=True)


def generate_playlist_interpretation(cluster_stats, song_count):
    """
    Generate quality interpretation for a selected playlist based on its characteristics
    """
    energy = cluster_stats.get('energy', 0.5)
    valence = cluster_stats.get('valence', 0.5)
    tempo = cluster_stats.get('tempo', 120.0)

    # Determine coherence based on variance proxy (using mean thresholds)
    coherence = []
    mood = ""
    suitability = ""

    # Energy interpretation
    if energy > 0.7:
        coherence.append("high energy")
        mood = "energetic"
        suitability = "workout, running, or party situations"
    elif energy < 0.4:
        coherence.append("low energy")
        mood = "calm"
        suitability = "chill, study, or relaxation contexts"
    else:
        coherence.append("moderate energy")
        mood = "balanced"
        suitability = "background listening or casual situations"

    # Valence interpretation
    if valence > 0.7:
        coherence.append("positive mood")
    elif valence < 0.4:
        coherence.append("melancholic mood")

    # Tempo interpretation
    if tempo > 130:
        coherence.append("fast tempo")
    elif tempo < 100:
        coherence.append("slow tempo")

    # Build interpretation
    interpretation = f"<strong>Playlist Character:</strong> This cluster shows {' and '.join(coherence)}. "

    if energy > 0.7 and tempo > 120:
        interpretation += f"The songs share similar intensity and speed, suggesting a coherent <strong>{mood} playlist</strong> suitable for {suitability}. "
    elif energy < 0.4 and tempo < 100:
        interpretation += f"The consistent low energy and tempo create a unified <strong>{mood} playlist</strong> ideal for {suitability}. "
    else:
        interpretation += f"The combination of audio features suggests a <strong>{mood} playlist</strong> that could work well for {suitability}. "

    # Add business context
    interpretation += "<br><br><strong>Quality Assessment:</strong> "

    # Coherence check (simple heuristic)
    if (energy > 0.7 or energy < 0.4) and (tempo > 130 or tempo < 100):
        interpretation += "The tight grouping of energy and tempo values suggests good internal coherence. This playlist would likely meet Moosic's quality standards with minimal human review."
    elif (energy > 0.6 or energy < 0.4) and (valence > 0.6 or valence < 0.4):
        interpretation += "The consistent energy and mood profile indicates a thematically coherent playlist. Human review might be needed to check genre compatibility."
    else:
        interpretation += "The moderate variation in audio features suggests a mixed cluster. While this could work as a generalist playlist, it may benefit from human curation to ensure flow and genre compatibility."

    # Add business recommendation
    interpretation += f"<br><br><strong>Business Recommendation:</strong> With {song_count} songs, this "
    if song_count >= 15:
        interpretation += "playlist has sufficient depth for customer use. Consider adding human review for optimal sequencing."
    elif song_count >= 8:
        interpretation += "playlist could work as a starter playlist. May need expansion before customer deployment."
    else:
        interpretation += "playlist is too small for customer use. Consider merging with a similar cluster or adding more songs."

    return interpretation


def show_algorithm_evaluation(algorithm_name, metrics, cluster_summary):
    """
    Show business-focused algorithm evaluation
    """
    import streamlit as st

    evaluations = {
        "Bisecting K-Means": f"""
        <div class="evaluation-box">

        <strong>Potential Strengths:</strong><br>
        • Produced {metrics['n_clusters']} balanced, well-separated playlists<br>
        • Iterative refinement often outperforms standard K-Means<br>
        • Creates more cohesive playlist groupings<br>
        • Better at avoiding poor initial cluster assignments

        <br><strong>Potential Weaknesses:</strong><br>
        • Requires specifying number of playlists upfront<br>
        • Iterative process can be slower than single-pass K-Means<br>
        • Results may vary between runs

        <br><strong>Suitability for Moosic:</strong><br>
        Excellent choice for production automation. Bisecting K-Means typically produces higher-quality, more balanced playlists than standard K-Means, reducing the need for human correction. The improved cluster quality makes it ideal for scaling Moosic's playlist creation while maintaining quality standards.

        </div>
        """,
        "K-Means": f"""
        <div class="evaluation-box">

        <strong>Potential Strengths:</strong><br>
        • Produced {metrics['n_clusters']} stable, predictable playlists<br>
        • Creates compact clusters with similar audio features<br>
        • Reproducible results—good for reliable automation<br>
        • Well-understood approach, easy to validate

        <br><strong>Potential Weaknesses:</strong><br>
        • Requires specifying number of playlists upfront<br>
        • Assumes playlists should be similar in size<br>
        • May group songs from different genres if they share audio features

        <br><strong>Suitability for Moosic:</strong><br>
        Solid starting point for automation efforts. K-Means generates consistent first-pass playlists that music experts can review and refine. The predictability makes it easier to validate quality and iterate on the approach. Good candidate for initial production testing.

        </div>
        """,
        "DBSCAN": f"""
        <div class="evaluation-box">

        <strong>Potential Strengths:</strong><br>
        • Found {metrics['n_clusters']} natural groupings without preset cluster count<br>
        • Identified {metrics['n_outliers']} outliers that may not fit any playlist<br>
        • Can discover irregular or niche playlist themes<br>
        • No need to specify playlist number in advance

        <br><strong>Potential Weaknesses:</strong><br>
        • Sensitive to parameter tuning (eps, min_samples)<br>
        • May leave songs ungrouped as outliers<br>
        • Can struggle with playlists of different densities<br>
        • Less predictable results than K-Means

        <br><strong>Suitability for Moosic:</strong><br>
        Useful for exploration and discovery phases. DBSCAN can reveal unexpected playlist themes and flag songs that need human attention. However, the sensitivity to parameters and potential for ungrouped songs means it may need more oversight. Consider using alongside other methods rather than as sole production approach.

        </div>
        """,
        "Hierarchical Clustering": f"""
        <div class="evaluation-box">

        <strong>Potential Strengths:</strong><br>
        • Created {metrics['n_clusters']} playlists with natural structure<br>
        • Reveals relationships between playlist candidates<br>
        • No assumption about playlist shape or size<br>
        • Helps understand music collection organization

        <br><strong>Potential Weaknesses:</strong><br>
        • More complex to interpret and explain to stakeholders<br>
        • Can be slower with large music libraries<br>
        • Results depend on linkage method choice<br>
        • Harder to scale for real-time playlist generation

        <br><strong>Suitability for Moosic:</strong><br>
        Valuable for exploration phase and understanding collection structure. Hierarchical clustering can help music experts discover natural categories and build playlist taxonomies. However, the complexity and scalability concerns make it less ideal for production automation. Best used as an analytical tool rather than generation engine.

        </div>
        """
    }

    st.markdown(evaluations.get(algorithm_name, ""), unsafe_allow_html=True)


def show_final_takeaway(algorithm_name):
    """
    Show final takeaway box with key learning for Moosic
    """
    import streamlit as st

    takeaways = {
        "Bisecting K-Means": """
        <div class="takeaway-box">

        <strong>🎯 Key Learning for Moosic:</strong><br><br>

        Bisecting K-Means produces superior playlist quality compared to standard K-Means through iterative refinement. This approach shows strong promise for production automation—music experts can focus on fine-tuning rather than extensive corrections.

        <br><br><strong>Recommended Next Steps:</strong>
        <ul>
        <li>Deploy as primary algorithm for automated playlist generation</li>
        <li>Implement quality metrics to track customer engagement</li>
        <li>Build human review workflow for edge cases</li>
        <li>Compare playlist quality against manually created benchmarks</li>
        </ul>

        </div>
        """,
        "K-Means": """
        <div class="takeaway-box">

        <strong>🎯 Key Learning for Moosic:</strong><br><br>

        K-Means can generate reliable first-pass playlist candidates with consistent audio characteristics. This approach shows promise for scaling Moosic's playlist creation—music experts could review and refine algorithm-generated playlists rather than starting from scratch.

        <br><br><strong>Recommended Next Steps:</strong>
        <ul>
        <li>Test with larger music library to validate consistency</li>
        <li>Implement human review workflow to assess quality</li>
        <li>Consider hybrid approach: algorithm suggests, experts curate</li>
        <li>A/B test algorithm-generated vs. expert-created playlists</li>
        </ul>

        </div>
        """,
        "DBSCAN": """
        <div class="takeaway-box">

        <strong>🎯 Key Learning for Moosic:</strong><br><br>

        DBSCAN reveals natural groupings and outliers that other methods miss. This suggests unsupervised learning can discover unexpected playlist themes and flag songs that don't fit well—valuable insights for human experts.

        <br><br><strong>Recommended Next Steps:</strong>
        <ul>
        <li>Use as exploratory tool to discover niche playlist opportunities</li>
        <li>Investigate outliers to understand edge cases</li>
        <li>Combine with K-Means for more robust playlist generation</li>
        <li>Develop parameter tuning strategy for consistent results</li>
        </ul>

        </div>
        """,
        "Hierarchical Clustering": """
        <div class="takeaway-box">

        <strong>🎯 Key Learning for Moosic:</strong><br><br>

        Hierarchical clustering exposes the natural structure of the music collection, helping experts understand relationships between genres and moods. This suggests value for building playlist taxonomies rather than direct playlist generation.

        <br><br><strong>Recommended Next Steps:</strong>
        <ul>
        <li>Use for collection analysis and taxonomy development</li>
        <li>Inform playlist strategy based on natural groupings</li>
        <li>Combine metadata (genre, era) with audio features for richer insights</li>
        <li>Consider for onboarding new music experts to understand catalog</li>
        </ul>

        </div>
        """
    }

    st.markdown(takeaways.get(algorithm_name, ""), unsafe_allow_html=True)
