import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# USER LOGIN SYSTEM
# -----------------------------
USER_CREDENTIALS = {
    "admin": "admin123",
    "user": "user123"
}

# Initialize session state
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "username" not in st.session_state:
    st.session_state.username = ""

def login(username, password):
    if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
        st.session_state.authenticated = True
        st.session_state.username = username
        st.success("✅ Login successful!")
    else:
        st.error("❌ Invalid username or password")

# -----------------------------
# LOGIN PAGE
# -----------------------------
if not st.session_state.authenticated:
    # Add background image with CSS
    page_bg_img = """
    <style>
    [data-testid="stAppViewContainer"] {
        background-image: url("https://images.unsplash.com/photo-1583150647472-d239652a12f5?q=80&w=327&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    [data-testid="stHeader"] {
        background: rgba(0,0,0,0);
    }
    [data-testid="stSidebar"] {
        background: rgba(255,255,255,0.8);
    }
    </style>
    """
    st.markdown(page_bg_img, unsafe_allow_html=True)

    st.title("Welcome to the Airline Analytics ")
    st.title("🔐 Login Page")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        login(username, password)

# -----------------------------
# MAIN APP WITH SIDEBAR
# -----------------------------
else:
    # Sidebar
    st.sidebar.write(f"👤 Logged in as: **{st.session_state.username}**")

    # Logout button
    if st.sidebar.button("Logout"):
        st.session_state.authenticated = False
        st.session_state.username = ""
        st.rerun()

    # Navigation Menu
    st.sidebar.subheader("Go to")
    page = st.sidebar.selectbox(
        "Navigation",
        ["Home", "Key Metrices", "Airline Passenger Experience Monitor",
         "Airline Service & Delay Impact Tracker", "Airline Passenger Segmentation & Loyalty Tracker", "Thankyou"]
    )

    # -----------------------------
    # HOME PAGE
    # -----------------------------
    if page == "Home":
        st.title("📌 Business Context")
        st.write(
            """
            To analyze passenger feedback and operational performance metrics in order to 
            identify key drivers of airline customer satisfaction, improve service quality across 
            touchpoints (booking, check-in, in-flight, baggage handling), and enhance overall 
            customer loyalty, leading to increased retention and positive brand reputation.
            """
        )

        st.title("🎯 Objectives")
        st.markdown(
            """
            - Deliver a superior and consistent passenger experience across all service touchpoints.  
            - Identify and address pain points in the customer journey, from booking to arrival.  
            - Leverage passenger feedback to enhance service quality and operational efficiency.  
            - Increase customer loyalty and retention through targeted service improvements.  
            - Reduce operational delays and improve on-time performance.  
            - Utilize data-driven insights for strategic decision-making and resource allocation.  
            """
        )

        st.title("📂 Sections Covered")
        st.markdown(
            """
            - Key Metrices  
            - Airline Passenger Experience Monitor  
            - Airline Service & Delay Impact Tracker  
            - Airline Passenger Segmentation & Loyalty Tracker  
            """
        )

    # -----------------------------
    # KEY METRICS PAGE
    # -----------------------------
    elif page == "Key Metrices":
        st.title("📊 High Level Metrics")

        # Load dataset
        df = pd.read_csv("Invistico_Airline.csv")
        df["Arrival Delay in Minutes"] = df["Arrival Delay in Minutes"].fillna(0)
        df["Satisfaction_Score"] = df["satisfaction"].map({"satisfied": 1, "dissatisfied": 0})

        # KPI calculations
        overall_satisfaction = df["Satisfaction_Score"].mean() * 100
        avg_satisfaction = df["Satisfaction_Score"].mean()
        on_time_performance = (df["Departure Delay in Minutes"].eq(0).mean()) * 100
        avg_delay_duration = df["Departure Delay in Minutes"].mean()
        avg_service_rating = df[["Inflight wifi service", "Seat comfort", "Food and drink",
                                 "Online boarding", "Baggage handling",
                                 "Inflight entertainment", "On-board service",
                                 "Leg room service", "Checkin service",
                                 "Cleanliness", "Online support",
                                 "Ease of Online booking", "Departure/Arrival time convenient", "Gate location"]].mean().mean()
        churn_risk = (df[(df["Customer Type"] == "Loyal Customer") &
                         (df["satisfaction"] == "dissatisfied")].shape[0] /
                      df[df["Customer Type"] == "Loyal Customer"].shape[0]) * 100
        avg_age = df["Age"].mean()
        df["Delayed"] = ((df["Departure Delay in Minutes"] > 0) | 
                     (df["Arrival Delay in Minutes"] > 0)).astype(int)
        percent_flights_delayed = df["Delayed"].mean() * 100
        avg_flight_distance = df["Flight Distance"].mean()
        dissatisfaction_rate = (df["satisfaction"].eq("dissatisfied").mean()) * 100
        avg_arrival_delay = df["Arrival Delay in Minutes"].mean()
        loyalty_ratio = (df[df["Customer Type"] == "Loyal Customer"].shape[0] /
                         df[df["Customer Type"] == "disloyal Customer"].shape[0])
        loyalty_satisfaction = (df[df["Customer Type"] == "Loyal Customer"]["Satisfaction_Score"].mean()) * 100
        passengers_affected_by_delay = (df[df["Departure Delay in Minutes"] > 0].shape[0] / len(df)) * 100
        total_passengers = len(df)
        total_passengers_k = int(total_passengers / 1000)  # convert to K

        # Helper for KPI cards
        def kpi_box(title, value, suffix=""):
            st.markdown(
                f"""
                <div style="padding:15px; background-color:#f8f9fa; border-radius:10px; 
                            box-shadow: 2px 2px 5px rgba(0,0,0,0.1); text-align:center;">
                    <h4 style="color:#333; margin:0;">{title}</h4>
                    <h2 style="color:#0078D7; margin:0;">{value:.2f}{suffix}</h2>
                </div>
                """, unsafe_allow_html=True)

        # Display in rows of 3
        col1, col2, col3 = st.columns(3)
        with col1: kpi_box("Overall Satisfaction %", overall_satisfaction, "%")
        with col2: kpi_box("Avg Satisfaction Score", avg_satisfaction)
        with col3: kpi_box("On-Time Performance %", on_time_performance, "%")

        col1, col2, col3 = st.columns(3)
        with col1: kpi_box("Avg Delay Duration", avg_delay_duration, " mins")
        with col2: kpi_box("Avg Service Rating", avg_service_rating)
        with col3: kpi_box("Churn Risk %", churn_risk, "%")

        col1, col2, col3 = st.columns(3)
        with col1: kpi_box("Avg Age", avg_age, " yrs")
        with col2: kpi_box("% Flights Delayed", percent_flights_delayed, "%")
        with col3: kpi_box("Avg Flight Distance", avg_flight_distance, " miles")

        col1, col2, col3 = st.columns(3)
        with col1: kpi_box("Dissatisfaction Rate %", dissatisfaction_rate, "%")
        with col2: kpi_box("Avg Arrival Delay", avg_arrival_delay, " mins")
        with col3: kpi_box("Passenger Loyalty Ratio", loyalty_ratio)

        col1, col2, col3 = st.columns(3)
        with col1: kpi_box("Loyalty Members Satisfaction %", loyalty_satisfaction, "%")
        with col2: kpi_box("% Passengers Affected by Delay", passengers_affected_by_delay, "%")
        with col3: kpi_box("Total Passengers", total_passengers_k, "K")

    # -----------------------------
    # AIRLINE PASSENGER EXPERIENCE MONITOR
    # -----------------------------
    elif page == "Airline Passenger Experience Monitor":
        st.title("✈ Airline Passenger Experience Monitor")

        df = pd.read_csv("Invistico_Airline.csv")
        df["Arrival Delay in Minutes"] = df["Arrival Delay in Minutes"].fillna(0)
        df["Satisfaction_Score"] = df["satisfaction"].map({"satisfied": 1, "dissatisfied": 0})

        # Pie Chart Satisfaction vs Dissatisfaction
        st.subheader("😊 Satisfaction vs 😞 Dissatisfaction %")
        satisfaction_dist = df["satisfaction"].value_counts(normalize=True) * 100
        st.table(satisfaction_dist.reset_index().rename(columns={"index": "Status", "satisfaction": "Percentage"}))
        fig1, ax1 = plt.subplots(figsize=(5, 5))
        ax1.pie(satisfaction_dist, labels=satisfaction_dist.index, autopct='%1.1f%%',
                startangle=90, colors=["#4CAF50", "#F44336"], wedgeprops={"edgecolor": "black"})
        ax1.axis('equal')
        st.pyplot(fig1)

        # Cabin Class Satisfaction vs Dissatisfaction
        st.subheader("✈ Satisfaction & Dissatisfaction % by Cabin Class")
        class_group = df.groupby("Class", observed=False)["satisfaction"].value_counts(normalize=True).mul(100).unstack().fillna(0)
        st.table(class_group)
        fig2, ax2 = plt.subplots(figsize=(6, 5))
        class_group[["satisfied", "dissatisfied"]].plot(kind="bar", ax=ax2, edgecolor="black",
                                                       color=["#4CAF50", "#F44336"], width=0.6)
        for c in ax2.containers:
            ax2.bar_label(c, fmt="%.1f%%", fontsize=8, label_type="edge")
        ax2.set_ylabel("% of Passengers")
        ax2.set_title("Satisfaction vs Dissatisfaction by Cabin Class")
        st.pyplot(fig2)

        # Delay bins Satisfaction vs Dissatisfaction
        st.subheader("⏱ Satisfaction & Dissatisfaction by Departure Delay (binned)")
        df["Delay_Bins"] = pd.cut(df["Departure Delay in Minutes"], bins=[0, 15, 60, 180, 600, 2000],
                                  labels=["0-15 mins", "16-60 mins", "61-180 mins", "181-600 mins", "600+ mins"])
        delay_group = df.groupby("Delay_Bins", observed=False)["satisfaction"].value_counts(normalize=True).mul(100).unstack().fillna(0)
        st.table(delay_group)
        fig3, ax3 = plt.subplots(figsize=(7, 5))
        delay_group[["satisfied", "dissatisfied"]].plot(kind="line", marker="o", ax=ax3)
        for i, v in enumerate(delay_group["satisfied"].values):
            ax3.text(i, v + 1, f"{v:.1f}%", ha="center", fontsize=8, color="#4CAF50")
        for i, v in enumerate(delay_group["dissatisfied"].values):
            ax3.text(i, v - 2, f"{v:.1f}%", ha="center", fontsize=8, color="#F44336")
        ax3.set_ylabel("Percentage")
        ax3.set_title("Satisfaction vs Dissatisfaction by Departure Delay")
        ax3.grid(True, linestyle="--", alpha=0.6)
        st.pyplot(fig3)

        # Service Ratings
        st.subheader("⭐ Average Service Ratings by Category")
        service_cols = ["Inflight wifi service", "Seat comfort", "Food and drink",
                        "Online boarding", "Baggage handling",
                        "Inflight entertainment", "On-board service",
                        "Leg room service", "Checkin service",
                        "Cleanliness", "Online support",
                        "Ease of Online booking", "Departure/Arrival time convenient", "Gate location"]
        avg_service_ratings = df[service_cols].mean().sort_values()
        st.table(avg_service_ratings.reset_index().rename(columns={"index": "Service Category", 0: "Avg Rating"}))
        fig4, ax4 = plt.subplots(figsize=(7, 6))
        avg_service_ratings.plot(kind="barh", ax=ax4, edgecolor="black", color="#2196F3", width=0.6)
        for i, v in enumerate(avg_service_ratings.values):
            ax4.text(v+0.05, i, f"{v:.2f}", va="center", fontsize=8)
        ax4.set_xlabel("Avg Rating")
        ax4.set_title("Average Service Ratings by Category")
        st.pyplot(fig4)

        # Flight Distance bins Satisfaction
        st.subheader("🛫 Avg Satisfaction Score by Flight Distance")
        df["Distance_Bins"] = pd.cut(df["Flight Distance"], bins=[0, 500, 1000, 2000, 4000, 10000],
                                     labels=["0-500 km", "501-1000 km", "1001-2000 km", "2001-4000 km", "4000+ km"])
        distance_satisfaction = df.groupby("Distance_Bins", observed=False)["Satisfaction_Score"].mean() * 100
        st.table(distance_satisfaction.reset_index().rename(columns={"Satisfaction_Score": "Avg Satisfaction %"}))
        fig5, ax5 = plt.subplots(figsize=(7, 5))
        ax5.plot(distance_satisfaction.index.astype(str), distance_satisfaction.values,
                 marker="o", color="#FF9800")
        for i, v in enumerate(distance_satisfaction.values):
            ax5.text(i, v+0.5, f"{v:.1f}%", ha="center", color="#FF9800", fontsize=8)
        ax5.set_xlabel("Flight Distance Bins")
        ax5.set_ylabel("Avg Satisfaction %")
        ax5.set_title("Avg Satisfaction by Flight Distance")
        ax5.grid(True, linestyle="--", alpha=0.6)
        st.pyplot(fig5)

        # Travel Type Satisfaction
        st.subheader("🧳 Satisfaction vs Dissatisfaction % by Type of Travel")
        travel_group = df.groupby("Type of Travel", observed=False)["satisfaction"].value_counts(normalize=True).mul(100).unstack().fillna(0)
        st.table(travel_group)
        fig6, ax6 = plt.subplots(figsize=(6, 5))
        travel_group[["satisfied", "dissatisfied"]].plot(kind="bar", ax=ax6, edgecolor="black",
                                                         color=["#4CAF50", "#F44336"], width=0.6)
        for c in ax6.containers:
            ax6.bar_label(c, fmt="%.1f%%", label_type="edge", fontsize=8)
        ax6.set_ylabel("% of Passengers")
        ax6.set_title("Satisfaction vs Dissatisfaction by Type of Travel")
        st.pyplot(fig6)

    # -----------------------------
    # AIRLINE SERVICE & DELAY IMPACT TRACKER
    # -----------------------------
    elif page == "Airline Service & Delay Impact Tracker":
        st.title("📉 Airline Service & Delay Impact Tracker")

        df = pd.read_csv("Invistico_Airline.csv")
        df["Arrival Delay in Minutes"] = df["Arrival Delay in Minutes"].fillna(0)
        df["Satisfaction_Score"] = df["satisfaction"].map({"satisfied": 1, "dissatisfied": 0})

        # Delay Severity
        df["Delay_Severity"] = pd.cut(
            df["Departure Delay in Minutes"],
            bins=[-1, 0, 15, 60, 180, 10000],
            labels=["On-Time", "Minor (1–15)", "Moderate (16–60)", "High (61–180)", "Severe (180+)"]
        )

        # % Passengers by Delay Severity
        st.subheader("% Passengers by Delay Severity")
        delay_counts = df["Delay_Severity"].value_counts(normalize=True) * 100
        st.table(delay_counts.reset_index().rename(columns={"index": "Delay Severity", "Delay_Severity": "Percentage"}))
        fig1, ax1 = plt.subplots(figsize=(7, 5))
        delay_counts.sort_index().plot(kind="barh", ax=ax1, color="#2196F3", edgecolor="black", width=0.6)
        for i, v in enumerate(delay_counts.sort_index().values):
            ax1.text(v + 0.5, i, f"{v:.1f}%", va="center", fontsize=8)
        ax1.set_xlabel("Percentage")
        ax1.set_title("% Passengers by Delay Severity")
        st.pyplot(fig1)

        # Avg Satisfaction Score by Delay Severity & Type of Travel
        st.subheader("Avg Satisfaction Score by Delay Severity & Type of Travel")
        sat_delay_travel = df.groupby(["Delay_Severity", "Type of Travel"], observed=False)["Satisfaction_Score"].mean().unstack() * 100
        st.table(sat_delay_travel)
        fig2, ax2 = plt.subplots(figsize=(8, 5))
        sat_delay_travel.plot(kind="bar", ax=ax2, edgecolor="black", width=0.65)
        for c in ax2.containers:
            ax2.bar_label(c, fmt="%.1f%%", fontsize=8, padding=2)
        ax2.set_ylabel("Avg Satisfaction %")
        ax2.set_title("Satisfaction by Delay Severity & Travel Type")
        st.pyplot(fig2)

        # Total Passengers by Delay Severity & Class
        st.subheader("Total Passengers by Delay Severity & Class")
        delay_class = df.groupby(["Delay_Severity", "Class"], observed=False).size().unstack().fillna(0)
        st.table(delay_class)
        fig3, ax3 = plt.subplots(figsize=(10, 6))
        delay_class.plot(kind="barh", stacked=False, ax=ax3, edgecolor="black", width=0.65)
        for c in ax3.containers:
            ax3.bar_label(c, label_type="edge", fontsize=8, padding = 3)
        ax3.set_xlabel("Total Passengers")
        ax3.set_title("Passengers by Delay Severity & Class")
        st.pyplot(fig3)

        # Avg Arrival & Departure Delay by Age Group
        st.subheader("Avg Arrival & Departure Delay by Age Group")
        bins = [0, 18, 30, 40, 50, 60, 80, 100]
        labels = ["<18", "18–30", "31–40", "41–50", "51–60", "61–80", "80+"]
        df["Age_Group"] = pd.cut(df["Age"], bins=bins, labels=labels)
        delay_age = df.groupby("Age_Group", observed=False)[["Arrival Delay in Minutes", "Departure Delay in Minutes"]].mean()
        st.table(delay_age)
        fig4, ax4 = plt.subplots(figsize=(8, 6))
        delay_age.plot(kind="bar", ax=ax4, edgecolor="black", width=0.7)
        for c in ax4.containers:
            ax4.bar_label(c, fmt="%.1f", fontsize=9, padding=3)
        ax4.set_ylabel("Avg Delay (Minutes)")
        ax4.set_title("Avg Arrival & Departure Delay by Age Group")
        # Move legend outside the plot
        ax4.legend(loc="upper center",bbox_to_anchor=(0.5, -0.15),  # place below chart
                   ncol=2,fontsize=9,frameon=False)
        st.pyplot(fig4)

        # % Satisfaction by Delay Severity
        st.subheader("% Satisfaction by Delay Severity")
        sat_by_delay = df.groupby("Delay_Severity", observed=False)["Satisfaction_Score"].mean() * 100
        st.table(sat_by_delay.reset_index().rename(columns={"Satisfaction_Score": "Satisfaction %"}))
        fig5, ax5 = plt.subplots(figsize=(7, 5))
        sat_by_delay.plot(kind="bar", ax=ax5, color="#4CAF50", edgecolor="black", width=0.6)
        for i, v in enumerate(sat_by_delay.values):
            ax5.text(i, v+0.5, f"{v:.1f}%", ha="center", fontsize=8)
        ax5.set_ylabel("Satisfaction %")
        ax5.set_title("% Satisfaction by Delay Severity")
        st.pyplot(fig5)

        # Funnel: Journey Satisfaction %
        st.subheader("Journey Satisfaction % by Stage (Funnel)")
        funnel_data = {
            "Booking": df["Ease of Online booking"].mean() * 20,
            "Check-in": df["Online boarding"].mean() * 20,
            "In-flight": df[["Seat comfort", "Food and drink", "Inflight entertainment"]].mean().mean() * 20,
            "Arrival": df["Baggage handling"].mean() * 20
        }
        funnel_df = pd.Series(funnel_data)
        st.table(funnel_df.reset_index().rename(columns={"index": "Stage", 0: "Satisfaction %"}))
        fig6, ax6 = plt.subplots(figsize=(7, 5))
        funnel_df.plot(kind="bar", ax=ax6, color="#9C27B0", edgecolor="black", width=0.6)
        for i, v in enumerate(funnel_df.values):
            ax6.text(i, v+0.5, f"{v:.1f}%", ha="center", fontsize=8)
        ax6.set_ylabel("Satisfaction %")
        ax6.set_title("Journey Satisfaction Funnel")
        st.pyplot(fig6)

    # -----------------------------
    # AIRLINE PASSENGER SEGMENTATION & LOYALTY TRACKER
    # -----------------------------
    elif page == "Airline Passenger Segmentation & Loyalty Tracker":
        st.title("👥 Airline Passenger Segmentation & Loyalty Tracker")

        df = pd.read_csv("Invistico_Airline.csv")
        df["Arrival Delay in Minutes"] = df["Arrival Delay in Minutes"].fillna(0)
        df["Satisfaction_Score"] = df["satisfaction"].map({"satisfied": 1, "dissatisfied": 0})

        # Total Passengers by Age Group
        st.subheader("Total Passengers by Age Group")
        bins = [0, 18, 30, 40, 50, 60, 80, 100]
        labels = ["<18", "18–30", "31–40", "41–50", "51–60", "61–80", "80+"]
        df["Age_Group"] = pd.cut(df["Age"], bins=bins, labels=labels)
        age_counts = df["Age_Group"].value_counts().sort_index()
        st.table(age_counts.reset_index().rename(columns={"index": "Age Group", "Age_Group": "Passengers"}))
        fig1, ax1 = plt.subplots(figsize=(7, 7))
        wedges, texts, autotexts = ax1.pie(age_counts, labels=age_counts.index, autopct='%1.1f%%', startangle=90, wedgeprops={"edgecolor": "black"},
                                           pctdistance=0.8,labeldistance=1.05)
        # Make % labels smaller and clearer
        for autotext in autotexts:
         autotext.set_fontsize(8)

        for text in texts:
         text.set_fontsize(9)
        ax1.axis('equal')
        st.pyplot(fig1)

        # Satisfaction % & Dissatisfaction % by Customer Type
        st.subheader("Satisfaction % vs Dissatisfaction % by Customer Type")
        cust_group = df.groupby("Customer Type", observed=False)["satisfaction"].value_counts(normalize=True).mul(100).unstack().fillna(0)
        st.table(cust_group)
        fig2, ax2 = plt.subplots(figsize=(6, 5))
        cust_group[["satisfied", "dissatisfied"]].plot(kind="bar", ax=ax2, edgecolor="black",
                                                       color=["#4CAF50", "#F44336"], width=0.6)
        for c in ax2.containers:
            ax2.bar_label(c, fmt="%.1f%%", label_type="edge", fontsize=8)
        ax2.set_ylabel("Percentage")
        ax2.set_title("Satisfaction vs Dissatisfaction by Customer Type")
        st.pyplot(fig2)

        # Loyalty Member Count by Age Group
        st.subheader("Loyalty Member Count by Age Group")
        loyalty_age = df[df["Customer Type"] == "Loyal Customer"]["Age_Group"].value_counts()
        st.table(loyalty_age.reset_index().rename(columns={"index": "Age Group", "Age_Group": "Loyalty Members"}))
        fig3, ax3 = plt.subplots(figsize=(7, 5))
        loyalty_age.plot(kind="barh", ax=ax3, color="#2196F3", edgecolor="black", width=0.6)
        for i, v in enumerate(loyalty_age.values):
            ax3.text(v+0.5, i, f"{v}", va="center", fontsize=8)
        ax3.set_xlabel("Loyalty Members")
        ax3.set_title("Loyalty Members by Age Group")
        st.pyplot(fig3)

        # Avg Satisfaction Score by Customer Type
        st.subheader("Avg Satisfaction Score by Customer Type")
        avg_sat_cust = df.groupby("Customer Type", observed=False)["Satisfaction_Score"].mean() * 100
        st.table(avg_sat_cust.reset_index().rename(columns={"Satisfaction_Score": "Avg Satisfaction %"}))
        fig4, ax4 = plt.subplots(figsize=(6, 5))
        avg_sat_cust.plot(kind="bar", ax=ax4, color="#FF9800", edgecolor="black", width=0.6)
        for i, v in enumerate(avg_sat_cust.values):
            ax4.text(i, v+0.5, f"{v:.1f}%", ha="center", fontsize=8)
        ax4.set_ylabel("Avg Satisfaction %")
        ax4.set_title("Avg Satisfaction Score by Customer Type")
        st.pyplot(fig4)

        # Passenger Segment Table
        st.subheader("Passenger Segment (Travel, Class, Customer Type)")
        seg_table = df.groupby(["Type of Travel", "Class", "Customer Type"], observed=False).size().reset_index(name="Passenger Count")
        st.dataframe(seg_table)

        # Avg Service Rating by Category & Customer Type
        st.subheader("Avg Service Rating by Service Category (Customer Type)")
        service_cols = ["Inflight wifi service", "Seat comfort", "Food and drink",
                        "Online boarding", "Baggage handling",
                        "Inflight entertainment", "On-board service",
                        "Leg room service", "Checkin service",
                        "Cleanliness", "Online support",
                        "Ease of Online booking", "Departure/Arrival time convenient", "Gate location"]
        avg_service_customer = df.groupby("Customer Type", observed=False)[service_cols].mean().T
        st.table(avg_service_customer)
        fig5, ax5 = plt.subplots(figsize=(12, 6))
        avg_service_customer.plot(kind="bar", ax=ax5, edgecolor="black", width=0.7)
        for c in ax5.containers:
            ax5.bar_label(c, fmt="%.1f", fontsize=8, padding=3)
        ax5.set_ylabel("Avg Rating")
        ax5.set_title("Avg Service Rating by Category & Customer Type")
        # Move legend outside the plot (to the right)
        ax5.legend(title="Customer Type", bbox_to_anchor=(1.05, 1), loc="upper left")

        # Rotate x labels for readability
        plt.xticks(rotation=45, ha="right")
        st.pyplot(fig5)

    # -----------------------------
    # THANK YOU PAGE
    # -----------------------------
    elif page == "Thankyou":
        st.title("🙏 Thank You")
        st.write("This dashboard was created to analyze airline passenger experience and operational performance.")
