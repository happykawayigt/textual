from textual.app import App, ComposeResult
from textual.containers import VerticalScroll
from textual.widgets import Static


async def test_scroll_target_restores_released_anchor() -> None:
    """Regression test for https://github.com/Textualize/textual/issues/6677."""

    class AnchorApp(App[None]):
        CSS = """
        VerticalScroll {
            height: 5;
        }
        Static {
            height: 1;
        }
        """

        def compose(self) -> ComposeResult:
            with VerticalScroll():
                for line in range(10):
                    yield Static(f"line {line}")

    app = AnchorApp()
    async with app.run_test() as pilot:
        scroller = app.query_one(VerticalScroll)
        scroller.anchor()
        await pilot.pause()

        scroller.scroll_up(animate=False, immediate=True)
        assert scroller._anchor_released

        scroller.scroll_to(
            y=scroller.max_scroll_y,
            animate=True,
            duration=1,
            immediate=True,
        )
        assert not scroller._anchor_released

        await scroller.mount(Static("new line"))
        await pilot.pause()
        assert scroller.scroll_y == scroller.max_scroll_y
