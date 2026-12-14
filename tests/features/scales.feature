# Feature file first draft

Feature: Scale Notes
    As a guitar player, I want to see the notes of a scale, so that I can practise them

    Scenario Outline: Show the notes of a chosen scale
        Given I'm on the scale page
        When I choose the scale <scale>

        Then I see the notes in this order <notes>

        Examples:
            | scale | notes |
            | c major | C, D, E, F, G, A, B |
            | a minor | A, B, C, D, E, F, G |
