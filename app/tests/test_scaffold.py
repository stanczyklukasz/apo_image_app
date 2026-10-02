from apo.__main__ import main


def test_package_entrypoint_is_importable(capsys) -> None:
    main()
    captured = capsys.readouterr()
    assert "APO scaffold ready" in captured.out
