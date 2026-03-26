"""
Playlist Clustering Dashboard for Moosic
Comparing K-Means, DBSCAN and Hierarchical Clustering for scalable playlist creation
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from helpers import (
    load_algorithm_data,
    get_cluster_summary,
    get_overall_metrics,
    show_business_context,
    show_algorithm_description,
    show_feature_explanation,
    generate_playlist_interpretation,
    show_algorithm_evaluation,
    show_final_takeaway
)

# Page configuration
st.set_page_config(
    page_title="Moosic Playlist Clustering Dashboard",
    page_icon="🎵",
    layout="wide"
)

# Custom CSS for professional business presentation
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
    }
    .main-header h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }
    .main-header .subtitle {
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
        opacity: 0.95;
        font-weight: 400;
    }
    .intro-text {
        margin-top: 1rem;
        font-size: 0.95rem;
        opacity: 0.9;
        line-height: 1.5;
    }
    .spotify-link {
        color: #1DB954;
        text-decoration: none;
        font-weight: 600;
    }
    .spotify-link:hover {
        text-decoration: underline;
    }
    .info-box {
        background: #f0f9ff;
        padding: 1.25rem;
        border-radius: 8px;
        border-left: 4px solid #3b82f6;
        margin: 1rem 0;
        line-height: 1.6;
    }
    .feature-box {
        background: #f9fafb;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    .evaluation-box {
        background: #fefce8;
        padding: 1.25rem;
        border-radius: 8px;
        border-left: 4px solid #eab308;
        margin: 1rem 0;
        line-height: 1.6;
    }
    .takeaway-box {
        background: #ecfdf5;
        padding: 1.25rem;
        border-radius: 8px;
        border-left: 4px solid #10b981;
        margin: 1rem 0;
        line-height: 1.6;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)


def main():
    # Header with title, subtitle and intro
    st.markdown("""
    <div class="main-header">
        <h1>🎵 Playlist Clustering Dashboard</h1>
        <p class="subtitle">Comparing K-Means, DBSCAN and Hierarchical Clustering for scalable playlist creation</p>
        <p class="intro-text">
            We tested whether songs can be automatically grouped into usable playlist candidates based on Spotify audio features.
            The goal is not to replace human curation immediately, but to evaluate a scalable prototype that could support Moosic's music experts.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
        st.header("⚙️ Controls")

        # Algorithm selection
        algorithm = st.selectbox(
            "Select Algorithm",
            ["Bisecting K-Means", "K-Means", "DBSCAN", "Hierarchical Clustering"],
            index=0
        )

        st.markdown("---")

        # Load data from dashboard/data/
        df = load_algorithm_data(algorithm)

        # Show data source info
        if df is not None and not df.empty:
            n_clusters = df['cluster_id'].nunique()
            n_songs = len(df)
            n_outliers = len(df[df['cluster_id'] == -1]) if -1 in df['cluster_id'].values else 0

            if n_outliers > 0:
                st.info(f"📊 **Data loaded:** {n_songs:,} songs | {n_clusters} clusters | {n_outliers} outliers")
            else:
                st.info(f"📊 **Data loaded:** {n_songs:,} songs | {n_clusters} clusters")

        if df is not None and not df.empty:
            unique_clusters = sorted(df['cluster_id'].unique())
            cluster_labels = [f"Cluster {c}" if c != -1 else "Outlier" for c in unique_clusters]
            cluster_map = dict(zip(cluster_labels, unique_clusters))

            selected_cluster_label = st.selectbox(
                "Select Playlist/Cluster",
                ["All Clusters"] + cluster_labels,
                index=0
            )

            if selected_cluster_label == "All Clusters":
                selected_cluster = None
            else:
                selected_cluster = cluster_map[selected_cluster_label]

            st.markdown("---")

            # Song limit
            max_songs = st.slider(
                "Maximum songs to display",
                min_value=5,
                max_value=100,
                value=10,
                step=5
            )

            show_sample_only = st.checkbox("Show only sample songs", value=False)

            st.markdown("---")

            # Algorithm info in sidebar
            st.subheader("What this algorithm is good at")
            show_algorithm_description(algorithm)

            st.markdown("---")

            st.subheader("Potential limitations")
            show_algorithm_limitations(algorithm)
        else:
            st.warning("No data available. Please place CSV files in the data/ directory.")
            return

    # Main area
    if df is None or df.empty:
        st.error(f"Could not load data for {algorithm}. Please check files in the data/ directory.")
        return

    # Filter data
    if selected_cluster is not None:
        df_filtered = df[df['cluster_id'] == selected_cluster].copy()
    else:
        df_filtered = df.copy()

    # Apply song limit
    if show_sample_only and 'energy' in df_filtered.columns:
        df_filtered = df_filtered.nlargest(max_songs, 'energy')
    else:
        df_filtered = df_filtered.head(max_songs)

    # Business Context Box
    st.header("📌 Business Context")
    show_business_context(algorithm)

    st.markdown("---")

    # Algorithm Description (simple, non-technical)
    st.header("🔍 How This Algorithm Works")
    show_algorithm_simple_description(algorithm)

    st.markdown("---")

    # KPI/Metrics Tiles
    st.header("📊 Key Metrics")
    metrics = get_overall_metrics(df)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Playlists/Clusters",
            value=f"{metrics['n_clusters']}"
        )

    with col2:
        st.metric(
            label="Total Songs",
            value=f"{metrics['n_songs']}"
        )

    with col3:
        st.metric(
            label="Avg Playlist Size",
            value=f"{metrics['avg_cluster_size']:.1f}"
        )

    with col4:
        if metrics.get('n_outliers', 0) > 0:
            st.metric(
                label="Outliers",
                value=f"{metrics['n_outliers']}",
                delta_color="inverse"
            )
        else:
            st.metric(
                label="Outliers",
                value="0"
            )

    st.markdown("---")

    # Why These Features explanation
    st.header("🎵 Why These Audio Features?")
    show_feature_explanation()

    st.markdown("---")

    # Cluster/Playlist Overview
    st.header("🎼 Playlist Overview")

    cluster_summary = get_cluster_summary(df)

    if not cluster_summary.empty:
        display_summary = cluster_summary.copy()
        display_summary['Playlist'] = display_summary['cluster_id'].apply(
            lambda x: f"Cluster {x}" if x != -1 else "Outlier"
        )

        # Rename columns for business audience
        column_mapping = {
            'cluster_id': 'Playlist',
            'song_count': 'Songs',
            'avg_energy': 'Avg Energy',
            'avg_valence': 'Avg Valence',
            'avg_tempo': 'Avg Tempo',
            'playlist_name': 'Playlist Name'
        }

        # Apply renaming
        display_summary = display_summary.rename(columns=column_mapping)

        # Reorder columns: Playlist first, then Playlist Name (if exists), then metrics
        cols = ['Playlist', 'Songs', 'Avg Energy', 'Avg Valence', 'Avg Tempo']
        if 'Playlist Name' in display_summary.columns:
            cols.insert(1, 'Playlist Name')

        display_summary = display_summary[cols]

        display_summary = display_summary.set_index('Playlist')

        st.dataframe(
            display_summary.style.format({
                'Songs': '{:.0f}',
                'Avg Energy': '{:.2f}',
                'Avg Valence': '{:.2f}',
                'Avg Tempo': '{:.1f}'
            }),
            use_container_width=True,
            height=200
        )

    st.markdown("---")

    # Visualisation
    st.header("📈 Playlist Distribution")

    if not cluster_summary.empty:
        fig = px.bar(
            cluster_summary,
            x='cluster_id',
            y='song_count',
            title='Number of Songs per Playlist',
            labels={
                'cluster_id': 'Playlist',
                'song_count': 'Number of Songs'
            },
            color='cluster_id',
            color_discrete_sequence=px.colors.qualitative.Set2
        )

        fig.update_layout(
            xaxis_title="Playlist",
            yaxis_title="Number of Songs",
            showlegend=False,
            height=400,
            plot_bgcolor='white'
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # Selected Playlist Detail View
    if selected_cluster is not None:
        st.header(f"🎵 Playlist Detail: {selected_cluster_label}")

        if not df_filtered.empty:
            # Get cluster stats for interpretation
            cluster_stats = df[df['cluster_id'] == selected_cluster][['energy', 'valence', 'tempo']].mean()

            # Show playlist quality interpretation
            st.subheader("💡 Playlist Quality Interpretation")
            interpretation = generate_playlist_interpretation(cluster_stats, len(df_filtered))
            st.markdown(f'<div class="info-box">{interpretation}</div>', unsafe_allow_html=True)

            st.markdown("---")

            # Song table
            st.subheader("🎶 Songs in This Playlist")

            display_df = df_filtered[[
                'track_name',
                'artist_name',
                'energy',
                'valence',
                'tempo',
                'spotify_url'
            ]].copy()

            display_df.columns = [
                'Track',
                'Artist',
                'Energy',
                'Valence',
                'Tempo',
                'Spotify'
            ]

            # Spotify links as clickable links
            display_df['Spotify'] = display_df['Spotify'].apply(
                lambda x: f'<a href="{x}" target="_blank" class="spotify-link">▶ Play in Spotify</a>' if pd.notna(x) and x else 'N/A'
            )

            st.markdown(display_df.to_html(escape=False, index=False), unsafe_allow_html=True)

            st.info(f"Showing {len(df_filtered)} songs from this playlist.")
        else:
            st.warning("No songs found in this playlist.")
    else:
        st.header("🎵 Song Overview")
        if not df_filtered.empty:
            display_df = df_filtered[[
                'track_name',
                'artist_name',
                'cluster_id',
                'energy',
                'valence',
                'tempo',
                'spotify_url'
            ]].copy()

            display_df.columns = [
                'Track',
                'Artist',
                'Playlist',
                'Energy',
                'Valence',
                'Tempo',
                'Spotify'
            ]

            display_df['Playlist'] = display_df['Playlist'].apply(
                lambda x: f"Cluster {x}" if x != -1 else "Outlier"
            )

            display_df['Spotify'] = display_df['Spotify'].apply(
                lambda x: f'<a href="{x}" target="_blank" class="spotify-link">▶ Play in Spotify</a>' if pd.notna(x) and x else 'N/A'
            )

            st.markdown(display_df.to_html(escape=False, index=False), unsafe_allow_html=True)

            st.info(f"Showing {len(df_filtered)} songs total.")
        else:
            st.warning("No songs found.")

    st.markdown("---")

    # Algorithm Evaluation
    st.header("⚖️ Algorithm Evaluation")
    show_algorithm_evaluation(algorithm, metrics, cluster_summary)

    st.markdown("---")

    # Final Takeaway
    st.header("🎯 Key Takeaway for Moosic")
    show_final_takeaway(algorithm)


def show_algorithm_limitations(algorithm_name):
    """Show potential limitations in sidebar"""
    limitations = {
        "Bisecting K-Means": """
        • Requires specifying number of clusters upfront
        • Iterative refinement can be slower than standard K-Means
        • May produce different results on different runs
        """,
        "K-Means": """
        • Requires specifying number of clusters upfront
        • Assumes clusters are similar in size
        • May struggle with irregular shapes
        """,
        "DBSCAN": """
        • Sensitive to parameter settings
        • May leave songs ungrouped (outliers)
        • Can struggle with varying cluster densities
        """,
        "Hierarchical Clustering": """
        • More complex to interpret results
        • Can be slower with large datasets
        • Results depend on linkage method
        """
    }

    st.markdown(limitations.get(algorithm_name, ""))


def show_algorithm_simple_description(algorithm_name):
    """Show simple, non-technical algorithm description"""
    descriptions = {
        "Bisecting K-Means": """
        <div class="info-box">
            <strong>Bisecting K-Means</strong> is an iterative refinement of K-Means that repeatedly divides clusters to create more balanced groupings. It often produces better results than standard K-Means by avoiding poor initial cluster assignments. This makes it particularly effective for creating diverse, well-separated playlist candidates.
        </div>
        """,
        "K-Means": """
        <div class="info-box">
            <strong>K-Means</strong> groups songs into a fixed number of playlists based on audio similarity. It works by finding natural groupings where songs within each playlist are similar to each other. This makes it a stable, predictable choice for generating consistent playlist candidates.
        </div>
        """,
        "DBSCAN": """
        <div class="info-box">
            <strong>DBSCAN</strong> identifies dense groups of similar songs and can detect outliers—songs that don't fit well into any playlist. It doesn't require specifying the number of playlists upfront, making it useful for discovering natural patterns in the music collection.
        </div>
        """,
        "Hierarchical Clustering": """
        <div class="info-box">
            <strong>Hierarchical Clustering</strong> builds playlist groupings step by step, revealing the natural structure and relationships between songs. This helps understand how different playlist candidates relate to each other, from broad categories to specific sub-genres.
        </div>
        """
    }

    st.markdown(descriptions.get(algorithm_name, ""), unsafe_allow_html=True)


if __name__ == "__main__":
    main()
