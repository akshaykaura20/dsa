# =========================
# ARRAY  → Think: "FAST LOOKUP, SLOW CHANGE"
# =========================

# Strength:
# - Direct index access (O(1))  → Very fast search
# - No extra pointer storage → Less memory per element

# Weakness:
# - Insert/Delete is slow (O(n)) → Shifting required
# - Fixed size (not flexible)
# - Can waste memory if size overestimated


# =========================
# LINKED LIST → Think: "FAST CHANGE, SLOW LOOKUP"
# =========================

# Strength:
# - Insert/Delete is fast (O(1)) → No shifting
# - Dynamic size (grows/shrinks easily)
# - Memory allocated as needed

# Weakness:
# - Search is slow (O(n)) → No direct indexing
# - Extra memory per node (stores pointer)