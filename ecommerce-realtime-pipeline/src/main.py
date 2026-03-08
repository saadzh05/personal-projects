import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

# Get the project root directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(project_root, 'data')
results_dir = os.path.join(project_root, 'results')

# Create results directory if it doesn't exist
os.makedirs(results_dir, exist_ok=True)

print("=" * 60)
print("E-COMMERCE DATA ANALYSIS")
print("=" * 60)

# --------------------------------------------
# 1. LOAD DATA
# --------------------------------------------

try:
    print("\n[1/9] Loading datasets...")
    events = pd.read_csv(os.path.join(data_dir, "events.csv"))
    categories = pd.read_csv(os.path.join(data_dir, "category_tree.csv"))
    items_p1 = pd.read_csv(os.path.join(data_dir, "item_properties_part1.csv"))
    items_p2 = pd.read_csv(os.path.join(data_dir, "item_properties_part2.csv"))
    items = pd.concat([items_p1, items_p2], ignore_index=True)
    
    # Convert timestamps
    events["timestamp"] = pd.to_datetime(events["timestamp"], unit="ms")
    items["timestamp"] = pd.to_datetime(items["timestamp"], unit="ms")
    print("✓ Data loaded successfully")
    print(f"  - Events: {len(events):,} rows")
    print(f"  - Categories: {len(categories):,} rows")
    print(f"  - Items: {len(items):,} rows")
    
except FileNotFoundError as e:
    print(f"✗ Error: Could not find data file - {e}")
    print(f"  Please ensure CSV files are in: {data_dir}")
    sys.exit(1)
except Exception as e:
    print(f"✗ Error loading data: {e}")
    sys.exit(1)

# --------------------------------------------
# 2. BASIC DATA CHECK
# --------------------------------------------

print("\n[2/9] Basic data inspection...")
print(f"\nEvents shape: {events.shape}")
print(events.head())

print(f"\nCategories shape: {categories.shape}")
print(categories.head())

print(f"\nItems shape: {items.shape}")
print(items.head())

# --------------------------------------------
# 3. EVENT DISTRIBUTION
# --------------------------------------------

print("\n[3/9] Analyzing event distribution...")
print("\nEvent distribution:")
event_counts = events["event"].value_counts()
print(event_counts)

# --------------------------------------------
# 4. USER FUNNEL ANALYSIS
# --------------------------------------------

print("\n[4/9] Calculating user funnel metrics...")

try:
    funnel = (
        events
        .groupby(["visitorid", "event"])
        .size()
        .unstack(fill_value=0)
    )
    
    funnel["viewed"] = funnel.get("view", 0) > 0
    funnel["added_to_cart"] = funnel.get("addtocart", 0) > 0
    funnel["purchased"] = funnel.get("transaction", 0) > 0
    
    total_users = funnel.shape[0]
    
    view_rate = funnel["viewed"].mean()
    cart_rate = funnel[funnel["viewed"]]["added_to_cart"].mean() if funnel["viewed"].sum() > 0 else 0
    purchase_rate = funnel[funnel["added_to_cart"]]["purchased"].mean() if funnel["added_to_cart"].sum() > 0 else 0
    
    print("\n" + "=" * 40)
    print("FUNNEL METRICS")
    print("=" * 40)
    print(f"Total users: {total_users:,}")
    print(f"View rate: {view_rate:.2%}")
    print(f"Add-to-cart after view: {cart_rate:.2%}")
    print(f"Purchase after cart: {purchase_rate:.2%}")
    print("=" * 40)
    
except Exception as e:
    print(f"✗ Error in funnel analysis: {e}")

# --------------------------------------------
# 5. ITEM PERFORMANCE
# --------------------------------------------

print("\n[5/9] Analyzing item performance...")

try:
    item_stats = (
        events
        .groupby(["itemid", "event"])
        .size()
        .unstack(fill_value=0)
    )
    
    item_stats["conversion_rate"] = (
        item_stats.get("transaction", 0) /
        item_stats.get("view", 1).replace(0, 1)  # Avoid division by zero
    )
    
    top_items = item_stats.sort_values("conversion_rate", ascending=False).head(10)
    
    print("\nTop 10 converting items:")
    print(top_items)
    
except Exception as e:
    print(f"✗ Error in item performance analysis: {e}")

# --------------------------------------------
# 6. CATEGORY ANALYSIS
# --------------------------------------------

print("\n[6/9] Analyzing category performance...")

try:
    item_category = (
        items[items["property"] == "categoryid"]
        .drop_duplicates(subset=["itemid"])
        [["itemid", "value"]]
        .rename(columns={"value": "categoryid"})
    )
    
    events_cat = events.merge(item_category, on="itemid", how="left")
    
    category_stats = (
        events_cat
        .groupby(["categoryid", "event"])
        .size()
        .unstack(fill_value=0)
    )
    
    category_stats["conversion_rate"] = (
        category_stats.get("transaction", 0) /
        category_stats.get("view", 1).replace(0, 1)  # Avoid division by zero
    )
    
    top_categories = category_stats.sort_values(
        "conversion_rate", ascending=False
    ).head(10)
    
    print("\nTop 10 converting categories:")
    print(top_categories)
    
except Exception as e:
    print(f"✗ Error in category analysis: {e}")

# --------------------------------------------
# 7. TIME ANALYSIS
# --------------------------------------------

print("\n[7/9] Analyzing temporal patterns...")

try:
    events["hour"] = events["timestamp"].dt.hour
    events["day_of_week"] = events["timestamp"].dt.dayofweek
    
    hourly_activity = events.groupby("hour").size()
    daily_activity = events.groupby("day_of_week").size()
    
    print("\nHourly activity:")
    print(hourly_activity)
    
    print("\nDaily activity (0=Monday, 6=Sunday):")
    print(daily_activity)
    
    # Plot hourly activity
    plt.figure(figsize=(12, 5))
    hourly_activity.plot(kind="bar", color='steelblue')
    plt.title("Events per Hour", fontsize=14, fontweight='bold')
    plt.xlabel("Hour of Day", fontsize=12)
    plt.ylabel("Number of Events", fontsize=12)
    plt.xticks(rotation=0)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # Save plot
    plot_path = os.path.join(results_dir, "hourly_activity.png")
    plt.savefig(plot_path, dpi=300, bbox_inches='tight')
    print(f"✓ Hourly activity plot saved to: {plot_path}")
    plt.close()
    
except Exception as e:
    print(f"✗ Error in time analysis: {e}")

# --------------------------------------------
# 8. ITEM FEATURE ENGINEERING
# --------------------------------------------

print("\n[8/9] Creating item feature matrix...")

try:
    item_features = (
        items
        .pivot_table(
            index="itemid",
            columns="property",
            values="value",
            aggfunc="last"
        )
    )
    
    print(f"\nItem feature table shape: {item_features.shape}")
    print(item_features.head())
    
except Exception as e:
    print(f"✗ Error in feature engineering: {e}")

# --------------------------------------------
# 9. SAVE RESULTS
# --------------------------------------------

print("\n[9/9] Saving results...")

try:
    funnel.to_csv(os.path.join(results_dir, "user_funnel.csv"))
    print(f"✓ Saved: user_funnel.csv")
    
    item_stats.to_csv(os.path.join(results_dir, "item_stats.csv"))
    print(f"✓ Saved: item_stats.csv")
    
    category_stats.to_csv(os.path.join(results_dir, "category_stats.csv"))
    print(f"✓ Saved: category_stats.csv")
    
    item_features.to_csv(os.path.join(results_dir, "item_features.csv"))
    print(f"✓ Saved: item_features.csv")
    
    print("\n" + "=" * 60)
    print("✓ ANALYSIS COMPLETED SUCCESSFULLY")
    print(f"  Results saved to: {results_dir}")
    print("=" * 60)
    
except Exception as e:
    print(f"✗ Error saving results: {e}")
    sys.exit(1)
