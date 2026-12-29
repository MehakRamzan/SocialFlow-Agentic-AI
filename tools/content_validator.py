def validate_content(content: dict):

    errors = []

    slides = content["slides"]
    hashtags = content["hashtags"]
    caption = content["caption"]

    # Validate slide count
    if len(slides) != 5:
        errors.append("Exactly 5 slides are required.")

    # Validate individual slides
    for index, slide in enumerate(slides, start=1):

        heading = slide["heading"]
        description = slide["description"]

        if slide["slide_number"] != index:
            errors.append(
                f"Slide {index}: Incorrect slide number."
            )

        if not heading.strip() or not description.strip():
            errors.append(
                f"Slide {index}: Empty heading or description."
            )

        if len(heading.split()) > 8:
            errors.append(
                f"Slide {index}: Heading exceeds 8 words."
            )

        if len(description.split()) > 20:
            errors.append(
                f"Slide {index}: Description exceeds 20 words."
            )

    # Validate hashtags
    if len(hashtags) != 5:
        errors.append("Exactly 5 hashtags are required.")

    if any(not tag.startswith("#") for tag in hashtags):
        errors.append("Every hashtag must start with #.")

    if len(set(tag.lower() for tag in hashtags)) != len(hashtags):
        errors.append("Duplicate hashtags detected.")

    # Validate caption
    if not caption.strip():
        errors.append("Caption cannot be empty.")

    if "#" in caption:
        errors.append("Remove hashtags from the caption.")

    if "[" in caption or "]" in caption:
        errors.append("Possible placeholder detected.")

    return errors