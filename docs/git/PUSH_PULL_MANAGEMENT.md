# Push & Pull Management

`PushPullManager` inspects ahead/behind divergence (`git rev-list --left-right --count`), blocks `push()` without `approved=True`, blocks force-push by default, and protects uncommitted changes on `pull()`.
