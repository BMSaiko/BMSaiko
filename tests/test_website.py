import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import render


def test_website_is_linked_in_readme():
    readme = render.render_readme({"login": "BMSaiko", "bio": "", "featured": []}, "https://example.github.io")
    assert "[example.github.io](https://example.github.io)" in readme


def test_website_must_be_plain_https():
    with pytest.raises(render.RenderError):
        render.check_cfg({"website": "javascript:alert(1)"})
