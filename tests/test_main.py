from bravura import main


def test_main(capsys):
    main()

    assert capsys.readouterr().out == "Hello from bravura!\n"
