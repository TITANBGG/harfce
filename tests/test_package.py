from importlib import metadata, resources


def test_no_runtime_dependencies() -> None:
    assert not metadata.requires("harfce")


def test_ships_type_information() -> None:
    assert resources.files("harfce").joinpath("py.typed").is_file()
