import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from validate_caption import validate_caption


def test_passes_clean_caption_with_cta():
    caption = "Just wrapped a kitchen reno in Calgary. Call us at (587) 225-3419 for a free quote."
    result = validate_caption(caption, required_cta="(587) 225-3419")
    assert result.passed is True
    assert result.errors == []


def test_fails_when_hashtags_in_caption_body():
    caption = "Big day for the team! #yyc #construction #calgaryhomes"
    result = validate_caption(caption, required_cta=None)
    assert result.passed is False
    assert "hashtags in caption body" in result.errors[0]


def test_fails_when_required_cta_missing():
    caption = "Big day for the team, thanks for the support!"
    result = validate_caption(caption, required_cta="(587) 225-3419")
    assert result.passed is False
    assert "missing required CTA" in result.errors[0]


def test_hashtag_list_length_between_10_and_12():
    from validate_caption import validate_hashtags

    result = validate_hashtags(["#a", "#b", "#c", "#d", "#e", "#f", "#g", "#h", "#i", "#j"])
    assert result.passed is True

    result = validate_hashtags(["#a", "#b", "#c"])
    assert result.passed is False
    assert "expected 10-12 hashtags" in result.errors[0]


def test_passes_caption_mentioning_hex_color_code():
    caption = "Our signature orange #E87722 ties every project together."
    result = validate_caption(caption, required_cta=None)
    assert result.passed is True
    assert result.errors == []


def test_passes_caption_with_url_fragment():
    caption = "See our work at https://example.com/gallery#kitchen-reno"
    result = validate_caption(caption, required_cta=None)
    assert result.passed is True
    assert result.errors == []
