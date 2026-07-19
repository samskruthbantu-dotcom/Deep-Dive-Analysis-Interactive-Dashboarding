# Funnel analysis
funnel_stages = ["visit", "product_page", "add_cart", "checkout", "purchase"]
# Assume synthetic stage flags in data; adapt to actual schema
stage_counts = [df[df["stage"] == s]["customer_id"].nunique() for s in funnel_stages]

fig, ax = plt.subplots(figsize=(10, 5))
colors = ["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"]
bars = ax.barh(funnel_stages[::-1], stage_counts[::-1], color=colors[::-1])
for bar, count in zip(bars, stage_counts[::-1]):
    ax.text(bar.get_width() + 100, bar.get_y() + bar.get_height()/2, f"{count:,}", va='center')
ax.set_xlim(0, max(stage_counts)*1.15)
plt.title("Purchase Funnel: User Drop-off by Stage")
plt.show()
