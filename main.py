 
# ==========================================
# INSTAGRAM PERFORMANCE ANALYSIS
# MCA Python Mini Project
# Libraries: Pandas, NumPy, Matplotlib, Seaborn
# ==========================================

# STEP 1: Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import FancyBboxPatch

# STEP 2: Load Dataset

data = pd.read_csv("instagram_data.csv")

print("\n========== INSTAGRAM DATA ==========")
print(data.head())

# STEP 3: Dataset Information

print("\n========== DATA INFORMATION ==========")
data.info()

print("\nDataset Shape:", data.shape)

# STEP 4: Data Cleaning

print("\n========== DATA CLEANING ==========")

data["Date"] = pd.to_datetime(data["Date"])

print("\nMissing Values:")
print(data.isnull().sum())

print("\nDuplicate Records:", data.duplicated().sum())

data = data.drop_duplicates()

numeric_columns = data.select_dtypes(include=np.number).columns
data[numeric_columns] = data[numeric_columns].fillna(0)

print("Cleaned Dataset Shape:", data.shape)

# STEP 5: Calculate Engagement

data["Total_Engagement"] = (
    data["Likes"] +
    data["Comments"] +
    data["Shares"] +
    data["Saves"]
)

data["Engagement_Rate"] = np.where(
    data["Reach"] > 0,
    (data["Total_Engagement"] / data["Reach"]) * 100,
    0
)

print("\n========== ENGAGEMENT ANALYSIS ==========")

print(data[[
    "Post_ID",
    "Content_Type",
    "Total_Engagement",
    "Engagement_Rate"
]])

# STEP 6: KPI Analysis

total_posts = len(data)
total_reach = data["Reach"].sum()
total_impressions = data["Impressions"].sum()
total_likes = data["Likes"].sum()
total_comments = data["Comments"].sum()
total_shares = data["Shares"].sum()
total_saves = data["Saves"].sum()
total_visits = data["Profile_Visits"].sum()
total_follows = data["Follows_Gained"].sum()

overall_engagement = (
    data["Total_Engagement"].sum() / total_reach * 100
    if total_reach > 0 else 0
)

print("\n========== INSTAGRAM KPI ANALYSIS ==========")

print("Total Posts:", total_posts)
print("Total Reach:", total_reach)
print("Total Impressions:", total_impressions)
print("Total Likes:", total_likes)
print("Total Comments:", total_comments)
print("Total Shares:", total_shares)
print("Total Saves:", total_saves)
print("Profile Visits:", total_visits)
print("Follows Gained:", total_follows)
print("Engagement Rate:", round(overall_engagement, 2), "%")

# STEP 7: Content Type Analysis

content_analysis = data.groupby("Content_Type").agg({
    "Reach": "sum",
    "Impressions": "sum",
    "Likes": "sum",
    "Comments": "sum",
    "Shares": "sum",
    "Saves": "sum",
    "Total_Engagement": "sum",
    "Follows_Gained": "sum"
})

content_analysis["Engagement_Rate"] = np.where(
    content_analysis["Reach"] > 0,
    content_analysis["Total_Engagement"] /
    content_analysis["Reach"] * 100,
    0
)

print("\n========== CONTENT TYPE ANALYSIS ==========")
print(content_analysis.round(2))

# STEP 8: Monthly Performance Analysis

data["Month"] = data["Date"].dt.to_period("M").astype(str)

monthly_analysis = data.groupby("Month").agg({
    "Reach": "sum",
    "Impressions": "sum",
    "Likes": "sum",
    "Total_Engagement": "sum",
    "Follows_Gained": "sum"
})

print("\n========== MONTHLY PERFORMANCE ==========")
print(monthly_analysis)

# STEP 9: Best Performing Content

best_reach_post = data.loc[data["Reach"].idxmax()]
best_engagement_post = data.loc[
    data["Total_Engagement"].idxmax()
]

print("\n========== BEST PERFORMING POSTS ==========")

print("Best Reach Post ID:", best_reach_post["Post_ID"])
print("Highest Reach:", best_reach_post["Reach"])

print("Best Engagement Post ID:", best_engagement_post["Post_ID"])
print("Highest Engagement:", best_engagement_post["Total_Engagement"])

# ==========================================
# STEP 10: PROFESSIONAL DASHBOARD DESIGN
# ==========================================

sns.set_theme(style="darkgrid")

# Theme Colors

background = "#10152B"
card_background = "#192440"
white = "#FFFFFF"

fig = plt.figure(figsize=(18, 14), facecolor=background)

# Main Heading

fig.text(
    0.5, 0.965,
    "INSTAGRAM PERFORMANCE ANALYSIS",
    ha="center",
    fontsize=24,
    fontweight="bold",
    color=white
)

fig.text(
    0.5, 0.925,
    "SOCIAL MEDIA ANALYTICS DASHBOARD",
    ha="center",
    fontsize=11,
    color="#B8C5E0"
)

# ==========================================
# STEP 11: KPI CARDS
# ==========================================

kpis = [
    ("TOTAL REACH", f"{total_reach:,}"),
    ("IMPRESSIONS", f"{total_impressions:,}"),
    ("LIKES", f"{total_likes:,}"),
    ("COMMENTS", f"{total_comments:,}"),
    ("SHARES", f"{total_shares:,}"),
    ("SAVES", f"{total_saves:,}"),
    ("PROFILE VISITS", f"{total_visits:,}"),
    ("NEW FOLLOWS", f"{total_follows:,}")
]

card_colors = [
    "#833AB4", "#405DE6", "#E1306C", "#C13584",
    "#F77737", "#5B51D8", "#0095F6", "#00A884"
]

for i, (label, value) in enumerate(kpis):

    row = i // 4
    col = i % 4

    x = 0.045 + col * 0.24
    y = 0.79 - row * 0.115

    ax = fig.add_axes([x, y, 0.215, 0.085])

    ax.set_axis_off()

    box = FancyBboxPatch(
        (0, 0), 1, 1,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        facecolor=card_colors[i],
        edgecolor="none",
        transform=ax.transAxes
    )

    ax.add_patch(box)

    ax.text(
        0.5, 0.68, label,
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
        color=white
    )

    ax.text(
        0.5, 0.30, value,
        ha="center",
        va="center",
        fontsize=18,
        fontweight="bold",
        color=white
    )

# ==========================================
# STEP 12: CHART LAYOUT
# ==========================================

gs = fig.add_gridspec(
    2, 2,
    left=0.09,
    right=0.96,
    bottom=0.07,
    top=0.57,
    hspace=0.85,
    wspace=0.30
)

# Common Chart Styling

def style_chart(ax, title, xlabel, ylabel):

    ax.set_facecolor(card_background)

    ax.set_title(
        title,
        color="white",
        fontsize=14,
        fontweight="bold",
        pad=18
    )

    ax.set_xlabel(
        xlabel,
        color="#D0D8E8",
        labelpad=8
    )

    ax.set_ylabel(
        ylabel,
        color="#D0D8E8",
        labelpad=8
    )

    ax.tick_params(
        colors="white",
        labelsize=9,
        pad=6
    )

    ax.grid(
        True,
        alpha=0.12,
        color="white"
    )

    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.margins(y=0.18)
     

    for spine in ax.spines.values():
        spine.set_visible(False)


# CHART 1: Monthly Performance


# CHART 1: Monthly Performance

ax1 = fig.add_subplot(gs[0, 0])

ax1.plot(
    monthly_analysis.index,
    monthly_analysis["Reach"],
    marker="o",
    linewidth=2.5,
    color="#8B5CF6",
    label="Reach"
)

ax1.plot(
    monthly_analysis.index,
    monthly_analysis["Impressions"],
    marker="s",
    linewidth=2.5,
    color="#F59E0B",
    label="Impressions"
)

style_chart(
    ax1,
    "Monthly Performance",
    "",
    "Count"
)

ax1.legend(
    facecolor=card_background,
    labelcolor="white",
    frameon=False
)

ax1.tick_params(axis="x", rotation=0)


# CHART 2: Content Type Engagement


# CHART 2: Content Type Engagement

ax2 = fig.add_subplot(gs[0, 1])

content_colors = sns.color_palette(
    "husl",
    len(content_analysis)
)

bars = ax2.bar(
    content_analysis.index.astype(str),
    content_analysis["Total_Engagement"],
    color=content_colors,
    width=0.55
)

style_chart(
    ax2,
    "Engagement by Content Type",
    "",
    "Total Engagement"
)

ax2.bar_label(
    bars,
    padding=4,
    color="white",
    fontsize=9
)



# CHART 3: Engagement Breakdown

ax3 = fig.add_subplot(gs[1, 0])

engagement_labels = [
    "Likes", "Comments", "Shares", "Saves"
]

engagement_data = [
    total_likes,
    total_comments,
    total_shares,
    total_saves
]

engagement_colors = [
    "#8B5CF6",
    "#06B6D4",
    "#14B8A6",
    "#F59E0B"
]

bars = ax3.bar(
    engagement_labels,
    engagement_data,
    color=engagement_colors,
    width=0.55
)

style_chart(
    ax3,
    "Engagement Breakdown",
    "",
    "Count"
)

ax3.bar_label(
    bars,
    padding=4,
    color=white,
    fontsize=9
)


# CHART 4: Content Distribution

ax4 = fig.add_subplot(gs[1, 1])

content_counts = data["Content_Type"].value_counts()

pie_colors = sns.color_palette(
    "husl",
    len(content_counts)
)

wedges, texts, autotexts = ax4.pie(
    content_counts,
    labels=content_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=pie_colors,
    pctdistance=0.72,
    wedgeprops={
        "edgecolor": background,
        "linewidth": 2
    },
    textprops={
        "color": white,
        "fontsize": 10
    }
)

for text in autotexts:
    text.set_fontweight("bold")
    text.set_color(white)

ax4.set_title(
    "Content Distribution",
    color=white,
    fontsize=13,
    fontweight="bold",
    pad=15
)

ax4.set_facecolor(card_background)
ax4.axis("equal")


# ==========================================
# STEP 13: SAVE DASHBOARD
# ==========================================

plt.savefig(
    "instagram_dashboard.png",
    dpi=300,
    facecolor=fig.get_facecolor(),
    bbox_inches="tight",
    pad_inches=0.3
)

print("\nDashboard saved successfully!")

plt.show()

# ==========================================
# STEP 14: EXPORT REPORTS
# ==========================================

data.to_csv(
    "instagram_analysis_report.csv",
    index=False
)

content_analysis.to_csv(
    "content_analysis_report.csv"
)

monthly_analysis.to_csv(
    "monthly_analysis_report.csv"
)

print("\nAll reports exported successfully!")

print("\n========== PROJECT COMPLETED ==========")
