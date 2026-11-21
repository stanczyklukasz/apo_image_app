"""Statyczna kontrola zakazu OpenCV i bibliotekowych histogramów w LAB1."""

import ast
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1] / "src" / "apo"


def test_no_opencv_in_manual_lab1_or_lab2_task1_algorithms() -> None:
    # Po dodaniu LAB2 nie wolno globalnie zakazywać OpenCV w katalogu algorithms:
    # PDF LAB2 pozwala użyć tej biblioteki w zadaniach 2–5.
    protected = ("histogram.py", "histogram_stats.py", "point.py", "arithmetic.py", "morphology.py")
    for name in protected:
        file = SOURCE / "algorithms" / name
        tree = ast.parse(file.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                assert not any(n.name.startswith(("cv2", "scipy", "matplotlib")) for n in node.names)
            if isinstance(node, ast.ImportFrom):
                assert not (node.module or "").startswith(("cv2", "scipy", "matplotlib"))
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                assert node.func.attr not in ("histogram", "calcHist", "bincount", "equalizeHist")
                if name == "morphology.py":
                    assert node.func.attr not in (
                        "erode",
                        "dilate",
                        "morphologyEx",
                        "minimum_filter",
                        "maximum_filter",
                        "sliding_window_view",
                        "min",
                        "max",
                        "amin",
                        "amax",
                    )


def test_histogram_plot_draws_individual_bars_and_not_library_charts() -> None:
    source = (SOURCE / "ui" / "histogram_plot.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    calls = {node.func.attr for node in ast.walk(tree) if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)}
    assert "drawRect" in calls
    assert "paintEvent" in {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    assert "bar" not in calls and "barh" not in calls
    assert "max_count" in source and "range(256)" in source
