
import streamlit as st
import html
from prompts import create_prompt
from generator import generate_content


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Content Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #101010;
    color: #F5F5F5;
    font-family: "Times New Roman", serif;
}

/* Main content area */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* All text font */
html, body, [class*="css"] {
    font-family: "Times New Roman", serif;
}

/* Main heading */
.main-title {
    color: #A3B86C;
    font-size: 42px;
    font-weight: bold;
    text-align: center;
    margin-bottom: 5px;
}

/* Subtitle */
.subtitle {
    color: #D0D0D0;
    text-align: center;
    font-size: 19px;
    margin-bottom: 30px;
}

/* Section headings */
.section-heading {
    display: inline-block;
    background-color: #687C3D;
    color: white;
    padding: 7px 15px;
    border-radius: 6px;
    font-size: 21px;
    font-weight: bold;
    margin-top: 15px;
    margin-bottom: 12px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #181818;
    border-right: 1px solid #394326;
}

[data-testid="stSidebar"] * {
    color: #F5F5F5;
    font-family: "Times New Roman", serif;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background-color: #222222;
    color: white;
    border-radius: 7px;
}

/* Labels */
label {
    color: #E5E5E5 !important;
    font-size: 17px !important;
}

/* Generate button */
.stButton > button {
    background-color: #687C3D;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 25px;
    font-size: 19px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background-color: #82994E;
    color: white;
    border: 1px solid #A3B86C;
}

/* Download button */
.stDownloadButton > button {
    background-color: #333333;
    color: white;
    border: 1px solid #687C3D;
    border-radius: 7px;
    width: 100%;
    font-size: 17px;
}

/* Generated content area */
.generated-box {
    background-color: #1D1D1D;
    border: 1px solid #536331;
    border-radius: 10px;
    padding: 20px;
    margin-top: 15px;
}

/* Generated title */
.generated-title {
    color: #A3B86C;
    font-size: 27px;
    font-weight: bold;
    margin-bottom: 15px;
}

/* Footer */
.footer {
    color: #888888;
    text-align: center;
    font-size: 15px;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        '<h2 style="color:#A3B86C;">✨ AI Content Studio</h2>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">About Project</div>',
        unsafe_allow_html=True
    )

    st.write(
        "AI Content Studio is an AI-powered application "
        "that helps users generate creative and professional "
        "content in seconds."
    )

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">Content Types</div>',
        unsafe_allow_html=True
    )

    st.write("• Blog Posts")
    st.write("• Instagram Captions")
    st.write("• Professional Emails")

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">Powered By</div>',
        unsafe_allow_html=True
    )

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Groq AI")

    st.markdown("---")

    st.caption("AI Content Studio | 2026")


# ---------------- MAIN HEADING ----------------

st.markdown(
    '<div class="main-title">AI Content Studio ✨</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Create engaging and professional content with Artificial Intelligence.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------- INPUT SECTION ----------------

st.markdown(
    '<div class="section-heading">Content Generator</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    content_type = st.selectbox(
        "Select Content Type",
        [
            "Blog Post",
            "Instagram Caption",
            "Professional Email"
        ]
    )

    tone = st.selectbox(
        "Select Tone",
        [
            "Professional",
            "Creative",
            "Friendly",
            "Formal",
            "Informative",
            "Persuasive",
            "Casual"
        ]
    )

with col2:

    audience = st.selectbox(
        "Target Audience",
        [
            "General Audience",
            "Students",
            "Professionals",
            "Business Owners",
            "Customers",
            "Social Media Users"
        ]
    )

    keywords = st.text_input(
        "Keywords (Optional)",
        placeholder="Enter keywords separated by commas"
    )


topic = st.text_area(
    "Enter Your Topic",
    placeholder="Write your topic here...",
    height=120
)


# ---------------- GENERATE CONTENT ----------------

if st.button("✨ Generate Content"):

    if not topic.strip():

        st.warning("Please enter a topic before generating content.")

    else:

        with st.spinner("AI is creating your content... Please wait."):

            try:

                prompt = create_prompt(
                    content_type,
                    topic,
                    tone,
                    audience,
                    keywords
                )

                result = generate_content(prompt)

                st.session_state.generated_result = result

                st.success("Your content has been generated successfully!")

            except Exception as e:

                st.error(f"Something went wrong: {str(e)}")


# ---------------- DISPLAY GENERATED CONTENT ----------------

if "generated_result" in st.session_state:

    result = st.session_state.generated_result

    title = str(result.get("title", "Generated Content"))

    content = str(result.get("content", ""))

    hashtags = result.get("hashtags", [])

    # Fix escaped newline characters
    content = (
        content
        .replace("\\r\\n", "\n")
        .replace("\\n", "\n")
        .replace("\\r", "\n")
    )

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">Generated Result</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        # Display generated title safely
        st.markdown(
            f'<div class="generated-title">{html.escape(title)}</div>',
            unsafe_allow_html=True
        )

        # Display content with proper line breaks
        st.markdown(
            '<div style="font-family:Times New Roman,serif;'
            'font-size:18px;color:#F5F5F5;'
            'white-space:pre-wrap;line-height:1.7;">'
            + html.escape(content)
            + '</div>',
            unsafe_allow_html=True
        )

        # Display hashtags
        if isinstance(hashtags, list) and hashtags:

            st.markdown("---")

            st.markdown(
                '<div class="section-heading">Hashtags</div>',
                unsafe_allow_html=True
            )

            safe_hashtags = [
                html.escape(str(tag)) for tag in hashtags
            ]

            st.markdown(
                " ".join(safe_hashtags)
            )

    # Download generated content
    download_text = (
        f"{title}\n\n"
        f"{content}\n\n"
        f"Hashtags:\n"
        f"{' '.join(str(tag) for tag in hashtags)}"
    )

    st.download_button(
        label="⬇️ Download Content",
        data=download_text,
        file_name="AI_Generated_Content.txt",
        mime="text/plain"
    )


# ---------------- FOOTER ----------------

st.markdown(
    '<div class="footer">'
    'Made with ❤️ using Python, Streamlit and Groq AI'
    '</div>',
    unsafe_allow_html=True
)
