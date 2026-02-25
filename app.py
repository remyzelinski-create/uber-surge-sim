import streamlit as st
import numpy as np

st.set_page_config(page_title="Uber Surge Simulation (RNSP)", layout="centered")

st.title("Uber Surge Pricing Simulation")
st.caption("Traditional Surge vs Revenue-Neutral Surge Pricing (RNSP)")

# -------------------
# Inputs
# -------------------
P0 = st.slider("Base fare (normal conditions) $", 5, 60, 20)
c0 = st.slider("Uber normal commission rate (%)", 5, 35, 20) / 100

demand = st.slider("Demand level", 50, 300, 120)
supply = st.slider("Drivers available", 50, 300, 120)

st.divider()
st.subheader("RNSP Policy Controls")

alpha = st.slider(
    "Fraction of surge passed to riders (0 = none, 1 = full surge)",
    0.0, 1.0, 0.6, 0.05
)

min_commission = st.slider("Minimum Uber commission (%)", 0, 20, 5) / 100
max_commission = st.slider("Maximum Uber commission (%)", 5, 35, 25) / 100

# -------------------
# Surge logic
# -------------------
ratio = demand / max(supply, 1)
surge_multiplier = 1 + np.clip((ratio - 1) * 1.2, 0, 6)

# -------------------
# Traditional Surge
# -------------------
price_trad = P0 * surge_multiplier
uber_trad = c0 * price_trad
driver_trad = (1 - c0) * price_trad

# -------------------
# RNSP
# -------------------
price_rnsp = P0 * (1 + alpha * (surge_multiplier - 1))

uber_target = c0 * P0  # revenue-neutral per ride
commission_rnsp = np.clip(
    uber_target / price_rnsp,
    min_commission,
    max_commission
)

uber_rnsp = commission_rnsp * price_rnsp
driver_rnsp = (1 - commission_rnsp) * price_rnsp

# -------------------
# Display
# -------------------
col1, col2 = st.columns(2)

with col1:
    st.markdown("### Traditional Surge")
    st.metric("Surge multiplier", f"{surge_multiplier:.2f}×")
    st.metric("Rider price", f"${price_trad:.2f}")
    st.metric("Uber revenue / ride", f"${uber_trad:.2f}")
    st.metric("Driver payout / ride", f"${driver_trad:.2f}")

with col2:
    st.markdown("### Revenue-Neutral Surge (RNSP)")
    st.metric("Rider price", f"${price_rnsp:.2f}")
    st.metric("Uber revenue target", f"${uber_target:.2f}")
    st.metric("Uber commission", f"{commission_rnsp*100:.1f}%")
    st.metric("Actual Uber revenue", f"${uber_rnsp:.2f}")
    st.metric("Driver payout / ride", f"${driver_rnsp:.2f}")

st.divider()

st.subheader("Key Takeaways")
st.write(
    f"- Riders save **${price_trad - price_rnsp:.2f}** vs traditional surge\n"
    f"- Drivers earn **${driver_rnsp - driver_trad:.2f} more per ride**\n"
    f"- Uber stays **revenue-neutral per ride** by adjusting commission"
)

st.caption(
    "Educational simulation. Numbers illustrate incentives, not Uber’s real algorithm."
)
