# Release Engineering

`ReleaseManager` inspects `VERSION`, recent tags, and commit history, generates Markdown release notes (`generate_notes()`), runs `ValidationProfile.RELEASE` in `prepare_release()`, and gates `create_tag()` behind `approved=True`.
