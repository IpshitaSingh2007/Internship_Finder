from datetime import date
import streamlit as st
import ui
import resume_card
import requests


st.set_page_config(page_title="COD ALMIGHTY", page_icon="☢️", layout="wide")
ui.apply_theme()
ui.ICONS.update({"Home": "🏠", "My Profile": "🪖", "Results": "📡"})
ui.ICONS["Survivor Card"] = "\U0001FAAA"
page = ui.sidebar(["Home", "My Profile", "Survivor Card", "Find Internships", "Results"])

if page == "Home":
    ui.dashboard()

# Profile page

elif page == "My Profile":
    st.title("My Student Profile")
    st.write("Upload your resume to generate your AI-powered student profile.")

    API_URL = "http://127.0.0.1:5001"

    if "profile_id" not in st.session_state:
        st.session_state.profile_id = None

    if "profile_data" not in st.session_state:
        st.session_state.profile_data = None

    resume = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

    if st.button("Generate Profile Preview", type="primary"):
        if resume is None:
            st.warning("Please upload your resume first.")
        else:
            try:
                response = requests.post(
                    f"{API_URL}/api/profile/preview",
                    files={
                        "resume": (
                            resume.name,
                            resume.getvalue(),
                            "application/pdf"
                        )
                    },
                    timeout=180
                )

                result = response.json()

                if response.ok and result.get("status") == "success":
                    st.session_state.profile_data = result.get("profile")
                    st.success("Profile generated successfully!")
                else:
                    st.error(result.get("message", "Profile generation failed."))

            except requests.RequestException as e:
                st.error(f"Could not connect to Flask backend: {e}")

    if st.session_state.profile_data:
        profile = st.session_state.profile_data

        st.subheader("Review Your AI-Generated Profile")

        edited = {}

        for key, value in profile.items():
            if isinstance(value, list):
                edited[key] = st.text_area(
                    key.replace("_", " ").title(),
                    value="\n".join(
                        str(item) if isinstance(item, str)
                        else str(item)
                        for item in value
                    ),
                    key=f"profile_{key}"
                )
                edited[key] = [
                    item.strip()
                    for item in edited[key].split("\n")
                    if item.strip()
                ]

            elif isinstance(value, dict):
                edited[key] = st.text_area(
                    key.replace("_", " ").title(),
                    value=str(value),
                    key=f"profile_{key}"
                )

            else:
                edited[key] = st.text_input(
                    key.replace("_", " ").title(),
                    value=str(value or ""),
                    key=f"profile_{key}"
                )

        approved = st.checkbox("I have reviewed and approved my profile.")

        if st.button("Save Approved Profile", type="primary"):
            if not approved:
                st.warning("Please approve your profile first.")
            else:
                try:
                    response = requests.post(
                        f"{API_URL}/api/profile/save",
                        json={
                            "approved": True,
                            "profile": edited
                        },
                        timeout=30
                    )

                    result = response.json()

                    if response.ok:
                        st.session_state.profile_id = result["profile_id"]
                        st.success("Your profile has been saved!")
                        st.write("Profile ID:", result["profile_id"])
                    else:
                        st.error(result.get("message", "Could not save profile."))

                except requests.RequestException as e:
                    st.error(f"Could not connect to Flask backend: {e}")


# Search page


elif page == "Find Internships":
    st.title("Find Your Internship 🎯")
    st.write("Discover opportunities tailored to your preferences.")

    # SEARCH METHOD
    st.subheader("1. Search Method")

    search_mode = st.radio(
        "Choose how you want to search",
        ["Discover", "Target Companies", "Hybrid"],
        horizontal=True
    )

    companies = []

    if search_mode in ["Target Companies", "Hybrid"]:
        company_input = st.text_input(
            "Enter company names",
            placeholder="Google, Microsoft, Amazon"
        )
        companies = [
            c.strip() for c in company_input.split(",") if c.strip()
        ]

    keywords = st.text_input(
        "Search by role or keyword",
        placeholder="Python Developer, Data Analyst, UI/UX Designer"
    )

    # ROLE AND DOMAIN
    st.divider()
    st.subheader("2. Internship Domain")

    domains = st.multiselect(
        "Select preferred profiles",
        [
            "Software Development",
            "Web Development",
            "App Development",
            "AI / Machine Learning",
            "Data Science",
            "Data Analytics",
            "Cybersecurity",
            "Cloud Computing",
            "DevOps",
            "Blockchain",
            "Electronics",
            "Robotics",
            "UI/UX Design",
            "Graphic Design",
            "Content Writing",
            "Digital Marketing",
            "Business Development",
            "Finance",
            "Human Resources",
            "Research"
        ]
    )

    # LOCATION
    st.divider()
    st.subheader("3. Location Preferences")

    country = st.selectbox(
        "Country",
        ["India", "Any country", "International"]
    )

    state = ""
    district = ""
    city = ""

    if country == "India":
        indian_states = [
            "Any state", "Andhra Pradesh", "Arunachal Pradesh",
            "Assam", "Bihar", "Chhattisgarh", "Goa", "Gujarat",
            "Haryana", "Himachal Pradesh", "Jharkhand",
            "Karnataka", "Kerala", "Madhya Pradesh",
            "Maharashtra", "Manipur", "Meghalaya", "Mizoram",
            "Nagaland", "Odisha", "Punjab", "Rajasthan",
            "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
            "Uttar Pradesh", "Uttarakhand", "West Bengal",
            "Delhi", "Jammu and Kashmir", "Ladakh"
        ]

        state = st.selectbox("State / UT", indian_states)

        col1, col2 = st.columns(2)

        with col1:
            district = st.text_input("District")

        with col2:
            city = st.text_input("City")

    locations = st.multiselect(
        "Other location preferences",
        ["Work from anywhere", "Remote", "International"]
    )

    # WORK TYPE
    st.divider()
    st.subheader("4. Work Preferences")

    col1, col2 = st.columns(2)

    with col1:
        work_type = st.selectbox(
            "Internship type",
            ["Both Full-time and Part-time", "Full-time", "Part-time"]
        )

    with col2:
        work_mode = st.selectbox(
            "Work mode",
            ["Any", "Work from Home", "On-site", "Hybrid"]
        )

    # STIPEND
    st.divider()
    st.subheader("5. Stipend Preferences")

    stipend = st.selectbox(
        "Stipend type",
        ["Any", "Paid", "Unpaid"]
    )

    min_stipend = st.number_input(
        "Minimum monthly stipend (₹)",
        min_value=0,
        max_value=100000,
        value=0,
        step=1000
    )

    # DURATION
    st.divider()
    st.subheader("6. Internship Duration")

    duration_range = st.slider(
        "Preferred duration (months)",
        min_value=1,
        max_value=36,
        value=(1, 6)
    )

    # DATES
    st.divider()
    st.subheader("7. Internship Dates")

    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input(
            "Internship starting from",
            value=date.today()
        )

    with col2:
        end_date = st.date_input(
            "Latest preferred internship end date",
            value=None
        )

    if end_date and end_date < start_date:
        st.error("End date cannot be earlier than start date.")

    # SKILLS
    st.divider()
    st.subheader("8. Skills")

    skill_categories = {
        "Programming": [
            "Python", "C", "C++", "Java", "JavaScript",
            "TypeScript", "R", "Go", "PHP", "Kotlin"
        ],
        "Web Development": [
            "HTML", "CSS", "React", "Node.js",
            "Django", "Flask", "Streamlit", "REST APIs"
        ],
        "AI and Machine Learning": [
            "Machine Learning", "Deep Learning",
            "Generative AI", "NLP", "Computer Vision",
            "Prompt Engineering", "TensorFlow", "PyTorch"
        ],
        "Data Science": [
            "SQL", "Excel", "Power BI", "Tableau",
            "Pandas", "NumPy", "Data Analysis", "Statistics"
        ],
        "Tools and Technologies": [
            "Git", "GitHub", "Linux", "Docker",
            "AWS", "Azure", "Firebase", "MongoDB",
            "MySQL", "PostgreSQL"
        ],
        "Cybersecurity": [
            "Network Security", "Ethical Hacking",
            "Cryptography", "Penetration Testing"
        ],
        "Design": [
            "UI/UX Design", "Figma", "Canva",
            "Wireframing", "Prototyping", "Graphic Design"
        ],
        "Soft Skills": [
            "Communication", "Leadership", "Teamwork",
            "Problem Solving", "Critical Thinking",
            "Time Management", "Adaptability", "Creativity",
            "Public Speaking", "Presentation Skills",
            "Research", "Collaboration", "Decision Making",
            "Project Management", "Analytical Thinking",
            "Attention to Detail", "Negotiation",
            "Conflict Resolution", "Organisation",
            "Emotional Intelligence", "Work Ethic"
        ]
    }

    selected_categories = st.multiselect(
        "Choose skill categories",
        list(skill_categories.keys())
    )

    available_skills = sorted({
        skill
        for category in selected_categories
        for skill in skill_categories[category]
    })

    skills = st.multiselect(
        "Select your skills",
        available_skills
    )

    other_skills = st.text_input(
        "Other skills",
        placeholder="Add skills separated by commas"
    )

    if other_skills:
        skills += [
            skill.strip()
            for skill in other_skills.split(",")
            if skill.strip()
        ]

    # SPECIAL FILTERS
    st.divider()
    st.subheader("9. Special Opportunities")

    col1, col2 = st.columns(2)

    with col1:
        for_women = st.checkbox("Internships for women")
        early_applicant = st.checkbox("Early applicant")
    
    with col2:
        fast_response = st.checkbox("Fast response")
        with_job_offer = st.checkbox("Pre-placement offer (PPO)")

    # SUBMIT
    st.divider()

    if st.button(
        "🔍 Find Internships",
        type="primary",
        use_container_width=True
    ):

        if end_date and end_date < start_date:
            st.error("Please correct your internship dates.")

        else:
            search_preferences = {
                "search_mode": search_mode,
                "companies": companies,
                "keywords": keywords,
                "domains": domains,
                "country": country,
                "state": state,
                "district": district,
                "city": city,
                "locations": locations,
                "work_type": work_type,
                "work_mode": work_mode,
                "stipend": stipend,
                "min_stipend": min_stipend,
                "min_duration_months": duration_range[0],
                "max_duration_months": duration_range[1],
                "start_date": str(start_date),
                "end_date": str(end_date) if end_date else None,
                "skills": skills,
                "for_women": for_women,
                "early_applicant": early_applicant,
                "fast_response": fast_response,
                "with_job_offer": with_job_offer
            }

            st.session_state["search_preferences"] = search_preferences

            st.success("Your search preferences have been saved!")
            st.json(search_preferences)

# Results page
elif page == "Results":
    st.title("Internship Results")
    st.info("Your discovered internships will appear here.")

elif page == "Survivor Card":
    resume_card.render()
