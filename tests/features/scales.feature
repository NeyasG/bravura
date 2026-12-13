# Feature file first draft

Feature: Scale Notes
    As a guitar player, I want to see the notes of a scale, so that I can practise them

    Scenario: C Major
        Given I'm on the scale page
        When I choose the scale c major

        Then I see the notes in this order C, D, E, F, G, A, B
