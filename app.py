
import streamlit as st

from src.prompts import build_content_prompt
from src.generator import generate_content


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="ContentFlow AI | Creator Studio",
    page_icon="✨",
    layout="wide"
)


# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "history": [],
    "step": 1,
    "content_format": "Instagram Reel",
    "brief": {},
    "latest_result": None,
    "latest_topic": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def next_step():
    st.session_state.step = min(st.session_state.step + 1, 4)


def previous_step():
    st.session_state.step = max(st.session_state.step - 1, 1)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.title("✨ ContentFlow AI")
    st.caption("Your AI-powered Creator Studio")

    st.divider()

    st.subheader("Your Workspace")
    st.caption(f"Step {st.session_state.step} of 4")
    st.progress(st.session_state.step / 4)

    st.divider()

    st.subheader("📚 Content History")

    if not st.session_state.history:
        st.caption("Your generated content will appear here.")

    else:
        for index, item in enumerate(
            reversed(st.session_state.history)
        ):
            with st.expander(
                item.get("topic", "Untitled content")
            ):
                st.caption(item.get("platform", ""))
                st.write(item.get("result", ""))


# ==================================================
# MAIN HEADER
# ==================================================

st.title("✨ ContentFlow AI")

st.subheader(
    "Your AI-powered Instagram & YouTube Creator Studio"
)

st.write(
    "Bring your ideas, images or videos. "
    "Let AI develop the content strategy and create original content."
)

st.divider()


# ==================================================
# STEP 1: FORMAT SELECTION
# ==================================================

if st.session_state.step == 1:

    st.header("01. Choose your content format")
    st.caption("What are you planning to create?")

    formats = [
        "Instagram Reel",
        "Instagram Post",
        "Instagram Carousel",
        "YouTube Shorts",
        "YouTube Long-form"
    ]

    selected_format = st.radio(
        "Select a format",
        formats,
        index=formats.index(st.session_state.content_format),
        label_visibility="collapsed"
    )

    st.session_state.content_format = selected_format

    st.divider()

    st.button(
        "Next: Build your brief →",
        type="primary",
        use_container_width=True,
        on_click=next_step
    )


# ==================================================
# STEP 2: CONTENT BRIEF AND MEDIA
# ==================================================

elif st.session_state.step == 2:

    content_format = st.session_state.content_format

    st.header("02. Tell us about your content")
    st.caption(f"Selected format: {content_format}")

    topic = st.text_input(
        "What is your content about? (Optional if media is uploaded)",
        placeholder="Example: 5 styling mistakes college students make",
        key="topic_input"
    )

    niche = st.selectbox(
        "Your content niche",
        [
            "Fashion",
            "Beauty & Skincare",
            "Fitness",
            "Food",
            "Travel",
            "Technology",
            "Education",
            "Entertainment",
            "Lifestyle",
            "Business",
            "Other"
        ],
        key="niche_input"
    )

    additional_context = ""
    post_description = ""
    carousel_description = ""

    video_duration = "Let AI decide"
    script_style = "Let AI decide"
    post_text = "Let AI decide"
    slide_count = "Let AI decide"
    carousel_type = "Let AI decide"

    uploaded_media = None
    carousel_images = []

    # VIDEO FORMATS

    if content_format in [
        "Instagram Reel",
        "YouTube Shorts",
        "YouTube Long-form"
    ]:

        st.subheader("Video details")

        additional_context = st.text_area(
            "Additional creative context (optional)",
            placeholder=(
                "Anything else AI should know? Add your creative ideas, "
                "scenes, dialogues or preferences. You can leave this blank."
            ),
            height=120,
            key="additional_context"
        )

        video_duration = st.selectbox(
            "Expected video duration",
            [
                "Under 30 seconds",
                "30–60 seconds",
                "1–3 minutes",
                "3–5 minutes",
                "5–10 minutes",
                "10–20 minutes",
                "20+ minutes",
                "Let AI decide"
            ],
            key="video_duration"
        )

        script_style = st.selectbox(
            "How should the script be delivered?",
            [
                "Voiceover",
                "Dialogue-based",
                "Voiceover + Dialogues",
                "No voice — text and visuals only",
                "Let AI decide"
            ],
            key="script_style"
        )

        uploaded_media = st.file_uploader(
            "Upload your video (optional)",
            type=["mp4", "mov", "webm"],
            key="video_upload"
        )

        if uploaded_media:
            st.video(uploaded_media)

    # INSTAGRAM POST

    elif content_format == "Instagram Post":

        st.subheader("Post details")

        post_description = st.text_area(
            "Additional post context (optional)",
            placeholder=(
                "Describe your image, message or creative idea. "
                "Leave blank if you want AI to decide."
            ),
            height=100,
            key="post_description"
        )

        uploaded_media = st.file_uploader(
            "Upload your post image (optional)",
            type=["jpg", "jpeg", "png", "webp"],
            key="post_upload"
        )

        if uploaded_media:
            st.image(uploaded_media, width=350)

        post_text = st.selectbox(
            "Should the image include text?",
            ["Yes", "No", "Let AI decide"],
            key="post_text"
        )

    # INSTAGRAM CAROUSEL

    elif content_format == "Instagram Carousel":

        st.subheader("Carousel details")

        carousel_description = st.text_area(
            "Additional carousel context (optional)",
            placeholder=(
                "Describe your idea or desired message. "
                "Leave blank if you want AI to develop the concept."
            ),
            height=100,
            key="carousel_description"
        )

        carousel_images = st.file_uploader(
            "Upload existing carousel images (optional)",
            type=["jpg", "jpeg", "png", "webp"],
            accept_multiple_files=True,
            key="carousel_upload"
        )

        if carousel_images:

            st.success(
                f"{len(carousel_images)} image(s) uploaded."
            )

            image_columns = st.columns(3)

            for index, image_file in enumerate(carousel_images):
                with image_columns[index % 3]:
                    st.image(
                        image_file,
                        use_container_width=True
                    )

        slide_count = st.selectbox(
            "Preferred number of slides",
            ["Let AI decide", "3", "5", "7", "10"],
            key="slide_count"
        )

        carousel_type = st.selectbox(
            "Carousel style",
            [
                "Educational",
                "Storytelling",
                "List / Checklist",
                "Tips and Tricks",
                "Promotional",
                "Let AI decide"
            ],
            key="carousel_type"
        )

    # OPTIONAL CREATOR INSPIRATION

    st.divider()
    st.subheader("Optional creator inspiration")

    creator_reference = st.text_input(
        "Creator username or public reference link",
        placeholder="@creatorname or public content URL",
        key="creator_reference"
    )

    reference_notes = st.text_input(
        "What do you like about this reference? (Optional)",
        placeholder="Example: storytelling, editing, humour, pacing",
        key="reference_notes"
    )

    # OPTIONAL KEYWORDS

    st.subheader("Your keywords (optional)")

    keywords = st.text_input(
        "Add keywords you want to target",
        placeholder="Example: winter fashion, budget styling",
        key="keywords_input"
    )

    # NAVIGATION

    st.divider()

    back_col, next_col = st.columns(2)

    with back_col:
        st.button(
            "← Back",
            use_container_width=True,
            on_click=previous_step
        )

    with next_col:

        if st.button(
            "Next: Creative preferences →",
            type="primary",
            use_container_width=True
        ):

            has_media = bool(uploaded_media) or bool(carousel_images)

            has_description = bool(
                additional_context.strip()
                or post_description.strip()
                or carousel_description.strip()
            )

            if not topic.strip() and not has_media and not has_description:

                st.warning(
                    "Please enter a topic, add a description "
                    "or upload media to continue."
                )

            else:

                brief = {
                    "topic": topic.strip(),
                    "niche": niche,
                    "content_format": content_format,
                    "additional_context": additional_context.strip(),
                    "post_description": post_description.strip(),
                    "carousel_description": carousel_description.strip(),
                    "creator_reference": creator_reference.strip(),
                    "reference_notes": reference_notes.strip(),
                    "keywords": keywords.strip(),
                    "video_duration": video_duration,
                    "script_style": script_style,
                    "post_text": post_text,
                    "slide_count": slide_count,
                    "carousel_type": carousel_type
                }

                if uploaded_media:

                    brief["media"] = [{
                        "name": uploaded_media.name,
                        "mime_type": uploaded_media.type,
                        "data": uploaded_media.getvalue()
                    }]

                elif carousel_images:

                    brief["media"] = [
                        {
                            "name": image_file.name,
                            "mime_type": image_file.type,
                            "data": image_file.getvalue()
                        }
                        for image_file in carousel_images
                    ]

                else:
                    brief["media"] = []

                st.session_state.brief.update(brief)
                st.session_state.step = 3
                st.rerun()


# ==================================================
# STEP 3: CREATIVE PREFERENCES
# ==================================================

elif st.session_state.step == 3:

    st.header("03. Define your creative direction")

    st.caption(
        "Choose your preferences or let AI make creative decisions."
    )

    # TARGET AUDIENCE

    st.subheader("Target audience")

    audience_mode = st.radio(
        "Who should decide your target audience?",
        [
            "Let AI suggest the best audience",
            "I'll define my target audience"
        ],
        key="audience_mode",
        horizontal=True
    )

    audience = ""

    if audience_mode == "I'll define my target audience":

        audience = st.text_area(
            "Describe your target audience",
            placeholder=(
                "Example: Women aged 18–25, college students, "
                "interested in affordable fashion."
            ),
            key="audience_input"
        )

    # CONTENT TONE

    st.divider()

    tone = st.multiselect(
        "Choose your content tone (optional)",
        [
            "Funny",
            "Humorous and Sarcastic",
            "Creative",
            "Relatable",
            "Storytelling",
            "Emotional",
            "Educational",
            "Bold",
            "Inspirational",
            "Conversational",
            "Luxury and Premium"
        ],
        default=["Creative"],
        key="tone_input"
    )

    # VISUAL AESTHETICS

    st.divider()

    aesthetics = st.multiselect(
        "Choose your visual aesthetics (optional)",
        [
            "Cinematic",
            "Aesthetic",
            "Minimal",
            "Dark and Moody",
            "Vintage",
            "Luxury",
            "Raw and Natural",
            "Documentary Style",
            "Colourful and Energetic",
            "Trend-inspired"
        ],
        default=["Aesthetic"],
        key="aesthetics_input"
    )

    # CONTENT GOAL

    st.divider()

    content_goal = st.selectbox(
        "What is your primary content goal?",
        [
            "Increase Views and Reach",
            "Gain Followers and Subscribers",
            "Increase Engagement",
            "Generate Sales",
            "Build Personal Brand",
            "Educate the Audience",
            "Entertainment",
            "Brand Awareness"
        ],
        key="goal_input"
    )

    # OUTPUT PREFERENCES

    st.divider()
    st.subheader("Output preferences")

    col1, col2 = st.columns(2)

    with col1:
        language = st.selectbox(
            "Output language",
            ["English", "Hindi", "Hinglish"],
            key="language_input"
        )

    with col2:
        content_length = st.selectbox(
            "Content length",
            ["Short", "Medium", "Long"],
            key="length_input"
        )

    variation_count = st.selectbox(
        "Number of unique variations",
        [1, 2, 3, 4, 5],
        index=2,
        key="variation_input"
    )

    # NAVIGATION

    st.divider()

    back_col, next_col = st.columns(2)

    with back_col:
        st.button(
            "← Back",
            use_container_width=True,
            on_click=previous_step
        )

    with next_col:

        if st.button(
            "Next: Review brief →",
            type="primary",
            use_container_width=True
        ):

            if (
                audience_mode == "I'll define my target audience"
                and not audience.strip()
            ):

                st.warning(
                    "Please describe your target audience."
                )

            else:

                # Convert the audience choice into the value
                # expected by the prompt engine.

                prompt_audience_mode = (
                    "AI decides"
                    if audience_mode == "Let AI suggest the best audience"
                    else "User-defined"
                )

                st.session_state.brief.update({
                    "audience_mode": prompt_audience_mode,
                    "audience": audience.strip(),
                    "tone": tone,
                    "aesthetics": aesthetics,
                    "content_goal": content_goal,
                    "language": language,
                    "content_length": content_length,
                    "variation_count": variation_count
                })

                st.session_state.step = 4
                st.rerun()


# ==================================================
# STEP 4: REVIEW AND GENERATE
# ==================================================

elif st.session_state.step == 4:

    st.header("04. Review your content brief")

    st.caption(
        "Review your information before generating content."
    )

    brief = st.session_state.brief

    st.subheader("Content details")

    st.write(
        "**Format:**",
        brief.get("content_format", "")
    )

    st.write(
        "**Topic:**",
        brief.get("topic") or "Not provided"
    )

    st.write("**Niche:**", brief.get("niche", ""))

    st.subheader("Uploaded media")

    media = brief.get("media", [])

    if media:
        for file in media:
            st.write(f"📎 {file['name']}")

        st.warning(
            "Media upload is saved in your brief, but visual AI analysis "
            "is not connected yet. Generation will use your written brief."
        )

    else:
        st.caption("No media uploaded.")

    st.subheader("Format-specific preferences")

    if brief.get("content_format") in [
        "Instagram Reel",
        "YouTube Shorts",
        "YouTube Long-form"
    ]:

        st.write(
            "**Video duration:**",
            brief.get("video_duration")
        )

        st.write(
            "**Script style:**",
            brief.get("script_style")
        )

        st.write(
            "**Additional context:**",
            brief.get("additional_context") or "Not provided."
        )

    elif brief.get("content_format") == "Instagram Post":

        st.write(
            "**Post description:**",
            brief.get("post_description") or "Not provided."
        )

        st.write(
            "**Image text:**",
            brief.get("post_text")
        )

    elif brief.get("content_format") == "Instagram Carousel":

        st.write(
            "**Carousel description:**",
            brief.get("carousel_description") or "Not provided."
        )

        st.write(
            "**Slide count:**",
            brief.get("slide_count")
        )

        st.write(
            "**Carousel style:**",
            brief.get("carousel_type")
        )

    st.subheader("Target audience")

    if brief.get("audience_mode") == "AI decides":
        st.write("AI will identify the most suitable target audience.")
    else:
        st.write(brief.get("audience", ""))

    st.subheader("Creative direction")

    st.write(
        "**Tone:**",
        ", ".join(brief.get("tone", [])) or "AI will decide."
    )

    st.write(
        "**Aesthetics:**",
        ", ".join(brief.get("aesthetics", [])) or "AI will decide."
    )

    st.write(
        "**Content goal:**",
        brief.get("content_goal", "")
    )

    st.subheader("Keywords and inspiration")

    st.write(
        "**Keywords:**",
        brief.get("keywords") or "AI will suggest relevant keywords."
    )

    st.write(
        "**Creator reference:**",
        brief.get("creator_reference") or "Not provided."
    )

    st.write(
        "**Reference notes:**",
        brief.get("reference_notes") or "Not provided."
    )

    st.subheader("Output preferences")

    st.write("**Language:**", brief.get("language", ""))
    st.write("**Content length:**", brief.get("content_length", ""))
    st.write("**Variations:**", brief.get("variation_count", ""))

    st.divider()

    # NAVIGATION

    back_col, generate_col = st.columns(2)

    with back_col:
        st.button(
            "← Back",
            use_container_width=True,
            on_click=previous_step
        )

    with generate_col:

        generate_clicked = st.button(
            "✨ Generate Complete Content Package",
            type="primary",
            use_container_width=True
        )

    # ==================================================
    # GEMINI CONTENT GENERATION
    # ==================================================

    if generate_clicked:

        try:

            with st.spinner(
                "✨ ContentFlow AI is developing your content strategy..."
            ):

                # 1. Build the prompt from the complete brief.
                prompt = build_content_prompt(brief)

                # 2. Send the prompt to Gemini.
                result = generate_content(prompt)

                # 3. Save the result.
                st.session_state.latest_result = result

                st.session_state.latest_topic = (
                    brief.get("topic")
                    or brief.get("content_format", "New content")
                )

                # 4. Add the result to content history.
                st.session_state.history.append({
                    "topic": st.session_state.latest_topic,
                    "platform": brief.get("content_format", ""),
                    "result": result
                })

            st.success("Your content package has been generated!")

        except Exception as error:

            st.error(
                f"Something went wrong during generation: {error}"
            )

    # ==================================================
    # DISPLAY GENERATED CONTENT
    # ==================================================

    if st.session_state.latest_result:

        st.divider()

        st.header("🎉 Your AI-generated content")

        st.markdown(
            st.session_state.latest_result
        )

        st.download_button(
            label="⬇️ Download Content Package",
            data=st.session_state.latest_result,
            file_name="contentflow_ai_content.txt",
            mime="text/plain",
            use_container_width=True
        )

        if st.button(
            "✨ Generate another package",
            use_container_width=True
        ):
            st.session_state.latest_result = None
            st.rerun()
