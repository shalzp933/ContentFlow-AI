
def build_content_prompt(brief):
    """
    Builds a detailed AI prompt using the user's ContentFlow AI brief.
    Supports Instagram and YouTube content formats.
    """

    content_format = brief.get("content_format", "Instagram Reel")
    topic = brief.get("topic") or "Use the uploaded media and additional context to identify the topic."
    niche = brief.get("niche", "")
    additional_context = brief.get("additional_context", "")
    post_description = brief.get("post_description", "")
    carousel_description = brief.get("carousel_description", "")

    creator_reference = brief.get("creator_reference", "")
    reference_notes = brief.get("reference_notes", "")
    keywords = brief.get("keywords", "")

    video_duration = brief.get("video_duration", "Let AI decide")
    script_style = brief.get("script_style", "Let AI decide")
    post_text = brief.get("post_text", "")
    slide_count = brief.get("slide_count", "Let AI decide")
    carousel_type = brief.get("carousel_type", "Let AI decide")

    audience_mode = brief.get("audience_mode", "AI decides")
    audience = brief.get("audience", "")

    tone = brief.get("tone", [])
    aesthetics = brief.get("aesthetics", [])
    content_goal = brief.get("content_goal", "Engagement")
    language = brief.get("language", "Hinglish")
    content_length = brief.get("content_length", "Medium")
    variation_count = brief.get("variation_count", 3)

    tone_text = ", ".join(tone) if isinstance(tone, list) else str(tone)
    aesthetics_text = (
        ", ".join(aesthetics)
        if isinstance(aesthetics, list)
        else str(aesthetics)
    )

    if not tone_text:
        tone_text = "Choose the most suitable tone."

    if not aesthetics_text:
        aesthetics_text = "Choose the most suitable visual aesthetic."

    if audience_mode == "AI decides":
        audience_instruction = (
            "Identify and suggest the most relevant target audience "
            "based on the topic, niche and content context."
        )
    else:
        audience_instruction = f"Target audience: {audience}"

    language_rules = {
        "English": "Write in natural, fluent English.",
        "Hindi": "Write in natural Hindi using Devanagari script.",
        "Hinglish": (
            "Write in natural Hinglish using Roman script. "
            "Mix Hindi and English naturally, like Indian social media creators."
        )
    }

    length_rules = {
        "Short": "Keep the content concise and impactful.",
        "Medium": "Provide balanced detail without unnecessary explanations.",
        "Long": "Provide detailed, well-structured and comprehensive content."
    }

    format_instructions = {
        "Instagram Reel": f"""
Create an Instagram Reel content package.

Video duration: {video_duration}
Script delivery preference: {script_style}

Include:
1. Three strong opening hook options.
2. Recommended creative angle.
3. Complete Reel script with timestamps or scene divisions.
4. Visual direction for every scene.
5. Voiceover or dialogue wherever required.
6. On-screen text.
7. Editing and transition suggestions.
8. Pattern interrupts to maintain viewer attention.
9. A strong Instagram caption.
10. Relevant hashtags and SEO keywords.
11. A clear call to action.
""",

        "YouTube Shorts": f"""
Create a YouTube Shorts content package.

Video duration: {video_duration}
Script delivery preference: {script_style}

Include:
1. Three curiosity-driven hooks.
2. Recommended creative angle.
3. Complete short-form video script.
4. Scene-by-scene visual directions.
5. Voiceover or dialogue wherever required.
6. On-screen text.
7. Retention techniques and pattern interrupts.
8. YouTube Shorts title options.
9. SEO-friendly description.
10. Relevant tags and keywords.
11. A strong call to action.
""",

        "YouTube Long-form": f"""
Create a complete YouTube long-form video package.

Video duration: {video_duration}
Script delivery preference: {script_style}

Include:
1. Three clickable but honest title options.
2. Recommended video angle.
3. Thumbnail concept and thumbnail text.
4. Strong opening hook.
5. Introduction.
6. Detailed video outline with chapters.
7. Complete structured script.
8. Visual and B-roll suggestions.
9. Retention techniques throughout the video.
10. SEO-friendly description.
11. Relevant tags and keywords.
12. Pinned comment suggestion.
13. Strong call to action.
""",

        "Instagram Post": f"""
Create an Instagram Post content package.

Post description: {post_description}
Text or message to include: {post_text}

Include:
1. Recommended creative concept.
2. Visual direction for the post.
3. Main headline or image text.
4. Supporting text, if relevant.
5. A compelling Instagram caption.
6. Relevant hashtags.
7. Searchable keywords.
8. A suitable call to action.

Make the content visually engaging and suitable for Instagram.
""",

        "Instagram Carousel": f"""
Create an Instagram Carousel content package.

Carousel type: {carousel_type}
Number of slides: {slide_count}
Carousel description: {carousel_description}

Include:
1. A strong cover slide that creates curiosity.
2. Slide-by-slide content and copy.
3. Visual direction for every slide.
4. A logical storytelling or educational flow.
5. A compelling final slide with a call to action.
6. Instagram caption.
7. Relevant hashtags.
8. Searchable keywords.

Every slide should provide value and encourage users to continue swiping.
"""
    }

    format_instruction = format_instructions.get(
        content_format,
        format_instructions["Instagram Reel"]
    )

    prompt = f"""
ROLE:
You are ContentFlow AI, an expert social media strategist,
creative director, scriptwriter and content growth specialist.

You specialise in Instagram and YouTube content,
particularly for Indian audiences, creators, brands and agencies.

YOUR OBJECTIVE:
Create original, engaging, audience-relevant and publication-ready
content based on the user's brief.

CONTENT BRIEF:

Content format: {content_format}
Topic: {topic}
Niche: {niche}
Content goal: {content_goal}

Additional context:
{additional_context or "No additional context provided."}

Creator inspiration:
{creator_reference or "No creator reference provided."}

Creator reference notes:
{reference_notes or "No additional reference notes."}

User-provided keywords:
{keywords or "No keywords provided. Suggest relevant keywords."}

AUDIENCE:
{audience_instruction}

CONTENT STYLE:

Tone preferences: {tone_text}
Visual aesthetics: {aesthetics_text}
Language: {language}
Content length: {content_length}

LANGUAGE RULES:
{language_rules.get(language, language_rules["Hinglish"])}

LENGTH RULES:
{length_rules.get(content_length, length_rules["Medium"])}

CREATIVE REQUIREMENTS:

1. Understand the topic before creating content.
2. Make the opening attention-grabbing.
3. Use curiosity, storytelling and audience psychology appropriately.
4. Prioritise retention, engagement, saves and shares.
5. Avoid generic, robotic or repetitive writing.
6. Make every creative decision relevant to the selected platform.
7. Use natural language rather than unnecessary jargon.
8. Never invent statistics, facts, testimonials or product claims.
9. If information is missing, do not fabricate it.
10. Keep the output practical and ready to use.

KEYWORD INTELLIGENCE:

Provide:
- Primary keywords.
- Secondary keywords.
- Long-tail keywords.
- Niche-specific keywords.
- Relevant hashtags.

Do not claim that a keyword or hashtag is trending unless verified trend data is available.

CREATOR INSPIRATION RULE:
If a creator reference is provided, use it only to understand
high-level characteristics such as pacing, storytelling,
energy or presentation style.

Never copy their scripts, captions, signature phrases or
distinctive creative expression.

VARIATION REQUIREMENTS:

Generate exactly {variation_count} complete and distinct variations.

Each variation must:
- Have a different creative angle.
- Use a different opening hook.
- Avoid repeating the same structure and sentences.
- Offer a meaningful alternative approach.
- Remain relevant to the user's brief.

FORMAT-SPECIFIC INSTRUCTIONS:

{format_instruction}

FINAL OUTPUT STRUCTURE:

1. CONTENT STRATEGY
   - Recommended audience.
   - Creative angle.
   - Content objective.
   - Why this approach suits the platform.

2. KEYWORD INTELLIGENCE
   - Primary keywords.
   - Secondary keywords.
   - Long-tail keywords.
   - Niche keywords.
   - Hashtags.

3. CONTENT VARIATIONS
   Generate exactly {variation_count} complete variations.

4. FINAL RECOMMENDATION
   Identify which variation is strongest and explain briefly why.

IMPORTANT:
Follow the selected content format.
Do not include irrelevant sections.
Do not claim guaranteed virality or guaranteed engagement.
Return clear, well-organised Markdown.
"""

    return prompt.strip()
